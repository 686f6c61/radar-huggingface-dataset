# corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-abliterated-Sushi-STQ-2.25bpw es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante "abliterated" (sin mecanismos de rechazo), preparado por el usuario corysus para su ejecución en Apple Silicon mediante el motor sushi. El modelo base es un MoE de 35B parámetros totales con 3B activos por token, desarrollado originalmente por el equipo Qwen, que incluye torre de visión y una ventana de contexto nativa de 1M tokens. La variante abliterated procede de orcarouter, que eliminó las capas de rechazo del modelo original.

La contribución de este repositorio es la cuantización STQ (Sushi Tensor Quantization) a 2.25 bits por peso en los expertos enrutados y formato SPEC1 K6 en el tronco denso, lo que reduce el peso residente en GPU a unos 12 GiB y permite ejecutar el modelo en un Mac mini M2 Pro de 16 GB con contexto de 120K tokens. La tabla PLE de n-gramas se mantiene en BF16 (~41 GB) y se mapea desde SSD, por lo que el pack completo ocupa ~50 GB en disco.

Es relevante porque demuestra la viabilidad de servir un MoE de 35B con visión y contexto largo en hardware de consumo Apple Silicon, algo que con cuantizaciones convencionales de 4 bits requeriría bastante más memoria. El interés práctico está en el despliegue local de un modelo sin censura con capacidades multimodales y ventana de contexto muy amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con GDN (gated delta network) y atención dispersa, más torre de visión |
| Parametros totales | 27.326.655.891 (según safetensors; el nombre comercial indica 35B) |
| Parametros activos | ~3B (según denominación A3B) |
| Longitud de contexto | 1M tokens nativa; probado con 120K en 13 GB de presupuesto |
| Tipos de cuantizacion | STQ PAIR1 K=2.25 (expertos enrutados), STQ SPEC1 K6 (tronco denso y lm_head), BF16 (tabla PLE, torre de visión, routers, norms), F32 (algunos componentes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack STQ propietario del motor sushi) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, con 40 capas de expertos enrutados. Incorpora una arquitectura híbrida GDN (gated delta network) que combina capas de atención dispersa con capas de estado recurrente, lo que reduce drásticamente la huella de KV cache: solo las capas de atención dispersa almacenan KV, permitiendo contextos de 120K tokens dentro de un presupuesto de 13 GB. Incluye además una torre de visión para entrada multimodal.

La cuantización STQ aplicada por corysus usa calibración LDLQ con ventana 16 y formato PAIR1 K=2.25 en los 40 niveles de expertos enrutados, y formato SPEC1 K6 con ventana 15 en el tronco denso y el lm_head. La tabla PLE de n-gramas se conserva en BF16 (unos 41 GB) y se mapea desde SSD en lugar de residir en memoria. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo original; la variante abliterated de orcarouter elimina las direcciones de rechazo mediante técnicas de abliteración, pero no se detallan los pasos exactos en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento si el modelo base lo soporta.
- Capacidades de visión: la torre de visión se conserva en BF16, por lo que acepta entradas de imagen.
- Contexto largo: ventana nativa de 1M tokens y configuraciones probadas de 120K con generaciones de 32K tokens.
- Modelo "uncensored": la abliteración elimina los mecanismos de rechazo, lo que permite respuestas sin filtros de contenido.
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (no verificado explícitamente en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en Apple Silicon mediante el motor sushi con decodificación especulativa MTP (multi-token prediction) y cuantización de KV a 8 bits.
- Compatible con prefix caching en disco (40 GB configurados en el ejemplo del autor).

## Casos de uso

- Asistente local sin censura en Mac: desplegar el pack en un Mac mini M2 Pro de 16 GB con sushi para conversaciones multi-turno sin restricciones de contenido, aprovechando el contexto de 120K tokens para mantener historiales largos.
- Análisis de documentos extensos: procesar contratos, informes o libros completos de hasta 120K tokens en una sola pasada, gracias a la arquitectura híbrida GDN que mantiene pequeño el KV cache.
- Descripción y análisis de imágenes en local: usar la torre de visión para tareas de captioning, OCR o inspección visual sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Generación de código en estación de trabajo: el modelo base Qwen4 tiene buen rendimiento en código; esta variante permite integrarlo en editores o pipelines locales en Apple Silicon sin depender de APIs externas.
- Investigación en seguridad y alineación: estudiar el comportamiento de un modelo abliterated frente al original para analizar qué capacidades y sesgos cambian al eliminar los rechazos.
- Prototipado de agentes con contexto largo: usar el soporte de tool calling y el contexto de 1M tokens para construir agentes que mantengan estado de sesiones largas en hardware de consumo.
- Servicio de inferencia en edge: desplegar el modelo en un Mac Studio o Mac mini como backend de una aplicación interna con presupuesto de memoria ajustado (12 GiB residentes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/residencia: ~12 GiB de pesos en GPU según el autor; pack completo en disco ~50 GB (incluye tabla PLE BF16 de ~41 GB mapeada desde SSD).
- Configuración probada: Apple Mac mini M2 Pro con 16 GB de memoria unificada, presupuesto de 13 GB, contexto 120K, max-tokens 32K, KV quant 8 bits, MTP activo y prefix cache en disco de 40 GB.
- GPU recomendadas: Apple Silicon (M2 Pro 16 GB como mínimo probado); no se documentan configuraciones para NVIDIA A100, H100 o RTX 4090, y el motor sushi está orientado a Apple Silicon.
- En consumer GPU NVIDIA: no disponible; el formato STQ y el motor sushi no están pensados para CUDA según la información disponible.
- Opciones de despliegue: motor sushi 1.9.2 o superior (`sushi serve --model <pack-dir> --mtp --kv-quant 8 --mtp-head-kv-quant --qwen-gdn 16`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica generaciones de 32K tokens "sólidas" en la configuración probada, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este pack (STQ 2.25bpw) | 27,3B totales / ~3B activos | 1M nativa, 120K probado | STQ 2.25 bpw | Apache 2.0 | Apple Silicon (sushi) |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B / ~3B activos | 1M | BF16 original | Apache 2.0 | Multiplataforma |
| Qwen/Qwen4-35B-A3B | 35B / ~3B activos | 1M | BF16 original | Apache 2.0 | Multiplataforma |

No se dispone de datos de benchmarks para comparar el rendimiento relativo de estas variantes; la comparación se limita a parámetros, contexto, licencia y plataforma de despliegue.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos puede degradar la coherencia en temas sensibles y aumentar la probabilidad de contenido dañino; no es adecuado para aplicaciones comerciales sin moderación externa.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización agresiva a 2.25 bits puede incrementar la pérdida de precisión frente al BF16 original.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe sin pruebas.
- La tabla PLE de ~41 GB debe residir en SSD y mapearse; el rendimiento depende de la velocidad del disco y no es apto para almacenamiento lento o en red.
- Requiere el motor sushi 1.9.2 o superior; no es compatible con llama.cpp, vLLM u otros runners habituales, lo que limita la portabilidad.
- Solo se ha validado en Apple Silicon; no hay garantías de funcionamiento en otras plataformas.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza uncensored del modelo traslada al desplegador la responsabilidad legal sobre el contenido generado.
- El número de parámetros reales (27,3B) difiere de la denominación comercial (35B); conviene verificar la arquitectura exacta antes de integrarlo en producción.
- Repositorio con muy pocas descargas (10) y sin likes: no hay validación comunitaria extensa de su calidad o estabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-2.25bpw
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor sushi: https://github.com/beamivalice/sushi
- Perfil del autor: https://huggingface.co/corysus
