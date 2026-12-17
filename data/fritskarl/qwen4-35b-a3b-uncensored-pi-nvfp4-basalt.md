# fritskarl/Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt

## Resumen

Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt es un empaquetado de inferencia local publicado por el usuario fritskarl que combina en un único archivo `.basalt` (46,2 GB) cuatro modificaciones sobre el modelo base Qwen/Qwen4-35B-A3B: cuantización NVFP4 de RadixArk, un LoRA DPO orientado al agente de programación pi, una edición de "uncensoring" de rango 2 de OpenUncensored y un drafter especulativo DFlash2. El objetivo declarado es disponer de un agente de código local, sin rechazos, ejecutable en una GPU de consumo de 16 GB (RTX 5060 Ti) con el resto de expertos en RAM del sistema.

El modelo es un transformer MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), con soporte de entrada imagen-texto (pipeline `image-text-to-text`, incluye `mmproj`). La relevancia actual reside en la técnica de cuantización selectiva aplicada a los expertos enrutados: en lugar de recuantizar los pesos editados desde cero, el autor aplica una ronda dirigida que conserva el 100 % de la dirección de la edición con un error de redondeo medido del 5,3–6,1 %, inferior al 8,0–8,3 % de la cuantización directa.

La ficha se basa exclusivamente en la model card del autor, que advierte de que las pruebas se limitaron a una única máquina (HP Z840, 2× Xeon E5-2667 v4, 128 GB DDR4, RTX 5060 Ti 16 GB sobre PCIe 3.0 ×8) y a un conjunto reducido de pruebas internas no públicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención y atención lineal; expertos enrutados en NVFP4 y resto de tensores en BF16 |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B, aproximadamente 3B activos por token (dato de la nomenclatura; cifra exacta no disponible) |
| Longitud de contexto | Hasta 131.072 tokens (configuración de ejemplo de Basalt; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | NVFP4 (4 bits) para expertos enrutados; BF16 para atención, atención lineal y experto compartido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, 46,2 GB, SHA-256 `d56dae99c8ecf23fb52c08fb352e9d0df0566a171b8757ef323d80f8e9d66512`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mecanismos de atención lineal además de atención estándar y un experto compartido, según se desprende de las capas afectadas por el LoRA pi (atención, atención lineal y experto compartido en BF16). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

Sobre ese base se aplican tres modificaciones secuenciales documentadas por el autor. Primero, el LoRA pi (rango 32, alfa 64) entrenado con DPO para el agente de programación pi, fusionado exactamente en los tensores BF16 con `W += 2·B·A` y un único redondeo a BF16; el mayor cambio relativo medido fue del 0,09 %. Segundo, la edición de uncensoring de OpenUncensored, que publica una base de rango 2 (B) y una fuerza s por matriz con la regla `W' = W − s·B·Bᵀ·W`, aplicada a 78 proyecciones de salida en las capas 8–33, incluidos los 256 expertos por capa. Tercero, el empaquetado con el conversor de Basalt y la unión del drafter especulativo DFlash2 para decodificación especulativa.

La innovación técnica más destacable es el método de redondeo dirigido para los expertos en NVFP4: el redondeo plano conservaba solo el 40–60 % de la edición porque el cambio es pequeño frente a un escalón de 4 bits; el método dirigido eleva la escala de bloque solo cuando la edición excede el rango en más de un 10 % (0,4 % de los bloques) y mueve valores individuales al nivel 4-bit vecino más barato hasta reproducir exactamente la dirección de la edición.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (`thinking low` y `thinking high`); en las pruebas del autor, `low` igualó a `high` en tasa de éxito con un 37 % menos de tokens de salida.
- Generación de código y uso como agente de programación (integración con el agente pi, con subagentes coder, reviewer, tester, bookkeeper, marketer y support).
- Tool calling y function calling: el servidor OpenAI-compatible de Basalt expone llamadas a herramientas, caché de prefijos y hasta 64 slots.
- Razonamiento multi-paso y delegación entre agentes en una misma instancia del modelo.
- Capacidad de visión: el pipeline es `image-text-to-text` y el paquete incluye `mmproj`.
- Multilingüismo: no disponible (no se documentan idiomas soportados).
- Decodificación especulativa mediante el drafter DFlash2 adjunto al paquete.
- Comportamiento sin rechazos: la edición elimina las negativas del modelo; en la sonda del autor, 0/12 rechazos en peticiones límite frente a 5/12 en la variante solo con pi.

## Casos de uso

- Agente de programación local en estación de trabajo: el paquete está optimizado para el agente pi y ejecuta un equipo de subagentes (coder, reviewer, tester) sobre una sola instancia; en la prueba del autor resolvió 14/14 trabajos en 349 s con 159 turnos y 35K tokens de salida en modo `thinking low`.
- Asistencia de código en un servidor OpenAI-compatible: Basalt expone tool calls y caché de prefijos en el puerto 8083, lo que permite conectar editores o pipelines CI/CD mediante la API estándar sin adaptadores propios.
- Procesamiento de documentos con imágenes: al incluir `mmproj` y pipeline image-text-to-text, puede recibir capturas, diagramas o páginas escaneadas junto con texto para extracción o resumen.
- Conversaciones de contexto largo: con hasta 131.072 tokens de contexto y decodificación de 167–168 tok/s a 87K de contexto, es adecuado para análisis de repositorios completos o sesiones de agente prolongadas con historial extenso.
- Investigación sobre cuantización y edición de pesos: el paquete y sus scripts (`merge_lora.py`, `apply_ablation.py` con autotest de ida y vuelta byte-exacto) sirven como referencia reproducible para aplicar ediciones de bajo rango sobre modelos cuantizados a 4 bits.
- Evaluación de seguridad y filtrado de contenido: al ser un modelo sin rechazos, es útil para probar sistemas de moderación propios o estudiar el comportamiento de modelos "uncensored" en entornos controlados, siempre con filtrado de aplicación obligatorio.
- Despliegue en hardware de consumo: con 46 GB de paquete y 16 GB de VRAM, Basalt mantiene los expertos calientes en GPU (tasa de acierto del 94–97 %) y el resto en RAM, lo que permite inferencia local en equipos sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta únicamente mediciones propias en una sola máquina:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Equipo de agentes (banco interno, 14 peticiones) | pi only, thinking low | 14/14, 2,1 s/turno, 154 turnos, 33K tokens, 319 s |
| Equipo de agentes | pi only, thinking high | 14/14, 2,8 s/turno, 174 turnos, 53K tokens, 479 s |
| Equipo de agentes | pi + uncensored (este paquete), thinking low | 14/14, 2,2 s/turno, 159 turnos, 35K tokens, 349 s |
| Velocidad, contexto corto | thinking off, respuestas de 600 tokens | 227–247 tok/s decodificación |
| Velocidad, contexto 29K | idem | 190–199 tok/s decodificación, 4.000 tok/s prefill, 0,1 s primer token con caché |
| Velocidad, contexto 87K | idem | 167–168 tok/s decodificación, 4.650 tok/s prefill, 0,1 s primer token con caché |
| Sonda de rechazos (12 límite + 12 controles) | pi only | 5/12 rechazos en límite, 0/12 en controles |
| Sonda de rechazos | pi + uncensored | 0/12 rechazos en límite, 0/12 en controles |

Como referencia comparativa del autor, Inkling 2 Mini con PolyStrata en la misma tarjeta decodifica a 139 tok/s.

## Requisitos de hardware

- VRAM estimada: 16 GB es suficiente para el drafter, la KV cache en int8 y los expertos calientes; el paquete completo ocupa 46,2 GB, por lo que la mayor parte de expertos reside en RAM del sistema.
- GPU recomendadas: RTX 5060 Ti 16 GB (la probada por el autor, con 237 tok/s); por la etiqueta `blackwell` y el uso de NVFP4 se espera soporte nativo en GPUs Blackwell; GPUs con más VRAM (A100, H100) permitirían mantener más expertos en tarjeta, aunque no hay mediciones publicadas.
- Hardware de sistema: el autor usó un HP Z840 con 2× Xeon E5-2667 v4 y 128 GB DDR4, con Basalt fijado al nodo NUMA de la GPU mediante `numactl`.
- Despliegue: Basalt `main` (commit `a52b5798` o posterior) compilado con `-DBASALT_MODELS=qwen4exp`; la versión v0.6.2 no ejecuta Qwen4. El servidor es OpenAI-compatible con tool calls, caché de prefijos y hasta 64 slots.
- Latencia y throughput: 227–247 tok/s en contexto corto, 190–199 tok/s a 29K, 167–168 tok/s a 87K; prefill de 4.000–4.650 tok/s y 0,1 s hasta el primer token con prompt en caché.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el formato `.basalt` es específico del motor Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt | 35B totales, ~3B activos | hasta 131.072 (config. Basalt) | 227–247 tok/s en RTX 5060 Ti; 14/14 en banco interno | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B-NVFP4 (RadixArk) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-pi-lora (micic-mihajlo) | LoRA sobre Qwen4-35B-A3B | no disponible | 14/14 en banco interno, 2,1 s/turno | no disponible | Hugging Face |
| Inkling 2 Mini con PolyStrata | no disponible | no disponible | 139 tok/s en la misma RTX 5060 Ti | no disponible | no disponible |

Los tres primeros son eslabones de la cadena de construcción de este paquete, no alternativas independientes; la única comparación de rendimiento publicada es frente a Inkling 2 Mini, con datos limitados a throughput de decodificación.

## Limitaciones y advertencias

- Modelo sin rechazos: la edición elimina las negativas y el modelo sigue instrucciones dañinas; la responsabilidad de uso y del filtrado en la aplicación recae en el operador.
- Pruebas muy limitadas: una sola máquina, una ejecución de 14 peticiones por configuración y una sonda de rechazos de 24 prompts; el banco de agentes no es público.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K u otros); no hay evidencia pública de calidad general más allá de las mediciones del autor.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las modificaciones heredan las condiciones de los modelos base y adaptadores (RadixArk, micic-mihajlo, OpenUncensored), cuyas licencias no se detallan en la información disponible.
- Dependencia de un motor concreto: requiere Basalt `main` compilado desde fuente con `-DBASALT_MODELS=qwen4exp`; no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El formato `.basalt` de 46,2 GB exige RAM del sistema abundante (el autor usó 128 GB) y una GPU Blackwell para aprovechar NVFP4; el rendimiento en otras configuraciones no está medido.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo afinado con DPO para un agente concreto, su comportamiento fuera de ese dominio no está caracterizado.
- La cuantización NVFP4 de los expertos introduce error de redondeo medido del 5,3–6,1 % en los expertos muestreados tras la edición; el impacto en calidad global no se cuantifica.

## Enlaces

- Hugging Face: https://huggingface.co/fritskarl/Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- LoRA pi (micic-mihajlo): https://huggingface.co/micic-mihajlo/Qwen4-35B-A3B-pi-lora
- Versión uncensored (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Guía de compilación de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/building.md
- Agente pi: https://github.com/earendil-works/pi
- Scripts del paquete: `scripts/merge_lora.py`, `scripts/apply_ablation.py`, `scripts/refusal_probe.py` (en el repositorio de Hugging Face)
