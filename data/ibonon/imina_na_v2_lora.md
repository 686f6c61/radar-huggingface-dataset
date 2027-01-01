# Ibonon/imina_na_v2_lora

## Resumen

Imina-Na V2 es un adaptador LoRA de tipo PEFT (rango 16, alpha 32) entrenado por Ibonon sobre el modelo base `unsloth/qwen2-vl-7b-instruct-unsloth-bnb-4bit`, que corresponde a la arquitectura Qwen2-VL-7B-Instruct. Su proposito declarado es clasificar topologias de grafos de transacciones para el protocolo Sigui, un proyecto centrado en DePIN, ciberseguridad y Web3. El adaptador modifica unicamente las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y no introduce pesos nuevos de vision ni de lenguaje mas alla de esa delta.

El modelo se presenta como un ejemplo de ajuste fino multimodal orientado a un dominio muy especifico: analisis de grafos de transacciones en redes como Ethereum, Arbitrum y Polygon. El autor reporta un entrenamiento sobre 100.000 grafos (subconjunto de un dataset de 1.000.000 de topologias etiquetadas) con cuantizacion de 4 bits y la pila Unsloth/PEFT/Transformers, dirigido a hardware AMD MI300X con ROCm. La relevancia actual es limitada pero ilustrativa: muestra un flujo de trabajo de LoRA multimodal sobre Qwen2-VL en GPU AMD, un caso poco comun frente al predominio de CUDA.

Conviene subrayar que la propia model card contiene una correccion de enero de 2027: se elimino una cifra de TTFT de 35,30 ms que estaba codificada a mano y no provenia de una ejecucion reproducible. La latencia inferior a 50 ms se describe como objetivo preliminar no medido, y el entrenamiento y la inferencia no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | Modelo base de 7B; el adaptador LoRA declara r=16 y lora_alpha=32, sin numero de parametros entrenables publicado (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenado en 4 bits (bnb-4bit via Unsloth); no se publican otros formatos |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | `unsloth/qwen2-vl-7b-instruct-unsloth-bnb-4bit` |
| Configuracion LoRA | r=16, lora_alpha=32, lora_dropout=0.0, modulos objetivo: q_proj, k_proj, v_proj, o_proj |
| Version de PEFT | 0.18.1 |
| Dataset de entrenamiento | `Ibonon/sigui-depin-1m` (1M grafos etiquetados); subconjunto declarado de 100.000 grafos (Ethereum, Arbitrum, Polygon) |
| Hardware objetivo | AMD MI300X con ROCm (no verificado de forma independiente) |
| Framework | Transformers, PEFT, Unsloth |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2-VL-7B-Instruct, un transformer multimodal que procesa imagenes y texto. La intervencion LoRA se limita a las cuatro proyecciones de atencion del bloque transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 16 y alpha 32, lo que implica una delta de bajo rango sobre esos pesos y deja congelado el resto del modelo base. No se mencionan cambios en el proyector visual ni en el tokenizador, por lo que la capacidad de vision proviene integramente del modelo base.

El entrenamiento se realizo con la pila Unsloth sobre el checkpoint cuantizado en 4 bits, con un subconjunto declarado de 100.000 grafos de transacciones etiquetados procedentes de las redes Ethereum, Arbitrum y Polygon. El autor reporta una perdida final de entrenamiento de 0,09189, sin verificar. No se documentan datos sobre numero de tokens, composicion exacta del dataset, regimen de RLHF o DPO, hiperparametros de entrenamiento ni semillas. El dataset asociado, `Ibonon/sigui-depin-1m`, cuenta con un preprint en Zenodo (DOI 10.5281/zenodo.20550562) que no ha pasado revision por pares. No se ha publicado una comparacion reproducible frente a la variante anterior de 2B (`Ibonon/imina_na_lora`).

## Capacidades

- Clasificacion de topologias de grafos de transacciones: tarea principal declarada del adaptador, orientada a detectar patrones en redes Ethereum, Arbitrum y Polygon.
- Procesamiento multimodal vision-lenguaje: heredado de Qwen2-VL-7B-Instruct, incluye entrada de imagen y texto.
- Razonamiento sobre imagenes de grafos: el uso previsto implica interpretar representaciones visuales de grafos de transacciones.
- Generacion de texto: capacidad del modelo base, no especificamente ajustada.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; la model card no lista idiomas.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Clasificacion de topologias de fraude en redes EVM: el adaptador se usaria para etiquetar grafos de transacciones de Ethereum, Arbitrum y Polygon segun la taxonomia del dataset Sigui, integrándose en un pipeline de analisis de riesgo on-chain que recibe imagenes de grafos y devuelve una clase.
- Monitorizacion de actividad DePIN: procesar representaciones de grafos de transacciones para identificar patrones de uso anomalo o coordinado en redes descentralizadas, aprovechando el ajuste especifico sobre datos del dominio.
- Analisis forense de incidentes Web3: dado un subgrafo extraido de una cadena, clasificar su topologia para priorizar la investigacion de movimientos de fondos sospechosos.
- Filtrado previo en pipelines de compliance: usar la clasificacion como primera etapa de triaje antes de un analisis mas costoso, reduciendo el volumen de transacciones que llegan a revision humana.
- Investigacion academica sobre seguridad en blockchains: emplear el adaptador y el dataset `sigui-depin-1m` como punto de partida reproducible para experimentos de clasificacion de grafos.
- Validacion de flujos LoRA multimodales en hardware AMD: servir de referencia practica para equipos que quieran ajustar Qwen2-VL sobre ROCm/MI300X con Unsloth y PEFT, en lugar de una pila CUDA.
- Prototipado de asistentes de analisis on-chain: combinar el modelo base conversacional con el adaptador para responder preguntas sobre una imagen de grafo, aunque esta capacidad conversacional no esta evaluada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de clasificacion de grafos. El unico dato numerico reportado es la perdida final de entrenamiento (0,09189), no verificada. La cifra de TTFT de 35,30 ms fue retirada en una correccion del 1 de enero de 2027 por estar codificada a mano; la latencia inferior a 50 ms se describe como objetivo preliminar no medido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia del modelo base Qwen2-VL-7B-Instruct, la inferencia en bf16 requiere del orden de 15-18 GB de VRAM para pesos, mas memoria para el procesador visual y el cache KV, que crece con la longitud de contexto.
- En 4 bits (bnb-4bit, configuracion usada en entrenamiento), el modelo base puede cargarse en torno a 5-7 GB de VRAM para pesos, con margen adicional para activaciones y cache.
- GPU recomendadas: AMD MI300X con ROCm, hardware objetivo declarado por el autor y no verificado. No hay guia oficial para GPUs NVIDIA.
- Compatibilidad con GPU de consumo: plausible en tarjetas con 16 GB o mas (por ejemplo, RTX 4090 o RTX 4080) usando el checkpoint base cuantizado en 4 bits, pero no esta validado ni documentado por el autor.
- Opciones de despliegue: el codigo de ejemplo usa `Transformers` + `PEFT` con `PeftModel.from_pretrained`. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI; al tratarse de un adaptador sobre un modelo multimodal de 7B, vLLM o TGI serian las rutas naturales, pero requieren verificacion.
- Latencia y throughput: no disponibles. No hay benchmark reproducible publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ibonon/imina_na_v2_lora | Adaptador sobre 7B | No disponible | LoRA multimodal para grafos DePIN | MIT | Hugging Face (0 descargas, 1 like) |
| Ibonon/imina_na_lora (2B) | Adaptador sobre ~2B | No disponible | Version anterior, sin comparacion reproducible | No disponible | Hugging Face |
| Qwen2-VL-7B-Instruct (base) | 7B | No disponible en esta ficha | Vision-lenguaje generalista | No disponible en esta ficha | Hugging Face |
| unsloth/qwen2-vl-7b-instruct-unsloth-bnb-4bit | 7B cuantizado | No disponible en esta ficha | Base cuantizado para fine-tuning eficiente | No disponible en esta ficha | Hugging Face |

La comparacion cuantitativa de rendimiento entre estas variantes no esta disponible: no existen benchmarks publicados ni una ablacion documentada entre la variante de 2B y la de 7B.

## Limitaciones y advertencias

- Cifra de latencia retirada: la model card reconoce que el dato de 35,30 ms se elimino por estar codificado a mano; cualquier referencia a rendimiento sub-50 ms es un objetivo no medido.
- Entrenamiento e inferencia no verificados de forma independiente en MI300X/ROCm.
- Dataset asociado con preprint en Zenodo no revisado por pares; la calidad y el etiquetado de los 1.000.000 de grafos no han sido auditados externamente.
- Perdida de entrenamiento reportada por el autor (0,09189) sin verificacion reproducible.
- Sin comparacion publicada frente a la variante 2B, por lo que no hay evidencia de que la ampliacion a 7B aporte mejoras.
- Longitud de contexto no documentada; el comportamiento del adaptador con grafos grandes o contextos largos es desconocido.
- Idiomas no documentados; no hay garantia de comportamiento en castellano u otras lenguas.
- Riesgo de alucinacion: al estar construido sobre un modelo generativo generalista, la clasificacion puede producir etiquetas plausibles pero incorrectas, especialmente fuera de la distribucion de las redes Ethereum, Arbitrum y Polygon.
- Sesgos en los datos: el dataset proviene de tres redes EVM concretas, por lo que la generalizacion a otras cadenas o a grafos con caracteristicas distintas no esta garantizada.
- Licencia MIT: permite uso comercial, pero el repositorio no detalla atribuciones requeridas para el modelo base ni para el dataset, cuya licencia no se especifica en la informacion disponible.
- El adaptador solo modifica las proyecciones de atencion; no se ajusta el proyector visual, lo que limita la adaptacion especifica de la percepcion visual.
- Repositorio con 0 descargas y tamano de 0.0 GB reportado, lo que puede indicar problemas de empaquetado o de subida de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ibonon/imina_na_v2_lora
- Dataset: https://huggingface.co/datasets/Ibonon/sigui-depin-1m
- Repositorio Sigui: https://github.com/ibonon/Sigui
- Preprint en Zenodo (DOI): 10.5281/zenodo.20550562
- Modelo base: https://huggingface.co/unsloth/qwen2-vl-7b-instruct-unsloth-bnb-4bit
- Variante anterior (2B): Ibonon/imina_na_lora (en Hugging Face)
