# Jotapex/qwen-monitoreo-legislativo

## Resumen

El repositorio Jotapex/qwen-monitoreo-legislativo es un paquete de inferencia en CPU orientado al seguimiento de sesiones legislativas chilenas. No se trata de un modelo entrenado desde cero, sino de una combinación de tres piezas: el modelo base Qwen/Qwen3.5-2B cuantizado a Q4_K_M, el proyector visual mmproj-F16 derivado de la versión GGUF de Unsloth y un adaptador LoRA propio en formato GGUF entrenado para reproducir estilo legislativo en castellano de Chile. El autor lo publica con licencia Apache 2.0 y lo distribuye como conjunto listo para ejecutarse con llama.cpp sobre un PC sin GPU dedicada.

La relevancia del paquete es acotada pero concreta: demuestra un flujo completo de adaptación de un modelo pequeño (2B) a un dominio especializado con recursos mínimos (26 informes Word, un PDF y dos ejemplos de alertas), y lo empaqueta con instrucciones reproducibles para Windows y llama.cpp. El adaptador se evalúa únicamente por pérdida de predicción de texto, que baja de 3,5485 a 3,3330 en tres sesiones reservadas, una métrica que mide estilo y continuación textual, no exactitud factual ni identificación de oradores.

Conviene subrayar que el componente visual no fue entrenado y que el reconocimiento de voz se delega a faster-whisper como proceso aparte. El modelo, por tanto, no constituye por sí solo un sistema de monitoreo legislativo completo, sino una pieza de generación y reformulación de texto con soporte de imagen heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-2B (detalle de arquitectura no disponible en la informacion proporcionada) |
| Parametros totales | 208.896 (dato reportado en safetensors; corresponde al adaptador LoRA, no al modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de despliegue documentada (`-c 4096`) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el proyector visual; LoRA en GGUF |
| Idiomas soportados | Espanol (es), con enfasis en castellano de Chile |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.5-2B-Q4_K_M.gguf, mmproj-F16.gguf, adapter.gguf) |

## Arquitectura y entrenamiento

El paquete se apoya en Qwen3.5-2B como modelo base, cuantizado a 4 bits (Q4_K_M) y acompañado del proyector visual F16 publicado por Unsloth. Sobre ese sustrato se aplica un adaptador LoRA entrenado por el autor con un corpus reducido: 26 informes en Word, un informe en PDF y dos ejemplos filtrados de alertas en primera persona aportados por el usuario. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO; los documentos fuente y los JSONL de entrenamiento no se incluyen en el repositorio.

La única métrica de entrenamiento publicada es la pérdida de predicción de texto en tres sesiones reservadas, que pasa de 3,5485 a 3,3330. El propio autor advierte que esa cifra mide estilo y continuación textual y no acredita identificación de oradores, cifras, citas, transcripción ni lectura visual. El componente visual no recibió entrenamiento adicional y el reconocimiento de voz queda fuera del paquete, delegado a faster-whisper. La innovación técnica es, por tanto, de empaquetado y adaptación de bajo coste, no arquitectónica.

## Capacidades

- Generación y reformulación de texto en castellano de Chile con estilo legislativo, incluyendo resúmenes en primera persona.
- Continuación de texto y adaptación de registro a partir de informes y alertas del dominio.
- Lectura de imágenes mediante el proyector visual heredado del modelo base: en la prueba documentada identificó correctamente «Comisión de Economía» y «09 de noviembre de 2026» en una página renderizada de un PDF de ejemplo.
- Ejecución íntegra en CPU con llama.cpp, sin GPU dedicada, cargando modelo, adaptador y proyector de forma simultánea.
- Servicio por API local mediante `llama-server` en el puerto 8080.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio o transcripción integrada: no disponible; la transcripción se realiza con faster-whisper como componente externo.

## Casos de uso

- Resumen de intervenciones parlamentarias: el adaptador reformula el texto de una indicación o intervención en primera persona y sin añadir hechos, tal como muestra el ejemplo de prompt incluido en la model card. Es adecuado porque el LoRA se entrenó específicamente con informes legislativos chilenos.
- Generación de alertas en primera persona: los dos ejemplos filtrados de alertas sirven de plantilla de estilo para producir avisos breves durante el seguimiento de una sesión, manteniendo el texto original de Whisper como referencia atribuible.
- Lectura de pantallazos y páginas renderizadas: con `mmproj-F16.gguf` el modelo puede extraer nombres de comisiones, fechas o rótulos visibles en capturas, útil para verificar datos mostrados en la retransmisión.
- Asistencia a la verificación de oradores: el prompt de ejemplo pide leer el nombre visible del orador y responder «no identificado» si no aparece, un patrón conservador que evita atribuciones no verificadas.
- Despliegue en equipos de bajo recursos: el paquete está pensado para un PC con CPU, 32 GB de RAM y gráficos integrados, lo que permite montar un puesto de seguimiento sin infraestructura GPU.
- Servicio de API local para integrar en un pipeline de monitoreo: `llama-server` expone el modelo con el adaptador y el proyector cargados, de modo que otras herramientas (por ejemplo, el transcriptor) pueden consultarlo por HTTP.
- Prototipado de adaptaciones de dominio con LoRA: el repositorio documenta el flujo completo de entrenamiento, empaquetado y publicación, y sirve de plantilla para adaptar modelos de 2B a otros dominios con corpus pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la pérdida de predicción de texto en tres sesiones reservadas:

| Metrica | Antes del adaptador | Despues del adaptador |
|---|---|---|
| Perdida de prediccion de texto (3 sesiones reservadas) | 3,5485 | 3,3330 |

El autor indica que la prueba se ejecutó con llama.cpp `b12847` en Windows, con 3 hilos y sin GPU dedicada, y que una sesión completa de monitoreo simultáneo con faster-whisper en el PC de destino aún no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU dedicada; el despliegue documentado usa `-ngl 0` (sin offload a GPU).
- RAM: el autor indica un PC con 32 GB de RAM como entorno de referencia, compartiendo memoria con faster-whisper.
- GPU recomendadas: no se documenta ninguna; el paquete está diseñado para CPU con gráficos integrados. Para offload parcial podría usarse cualquier GPU compatible con llama.cpp, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: no se aportan mediciones; el modelo base de 2B en Q4_K_M es de tamaño reducido, pero el autor no publica cifras de VRAM ni de velocidad en GPU.
- Opciones de despliegue: llama.cpp (probado con `b12847` en Windows), `llama-server` para API local en el puerto 8080, y los scripts `ejecutar_cpu.ps1` incluidos. No se mencionan vLLM, Ollama ni TGI.
- Hilos y contexto: 3 hilos y contexto de 4096 tokens en la configuración de referencia, reservando el resto de hilos del Ryzen para faster-whisper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jotapex/qwen-monitoreo-legislativo | 2B (base) + LoRA | 4096 en despliegue | Paquete GGUF con LoRA legislativo chileno y proyector visual | Apache 2.0 | Hugging Face, 1403 descargas |
| Qwen/Qwen3.5-2B | 2B | no disponible en la informacion proporcionada | Modelo base generalista | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-2B-GGUF | 2B | no disponible en la informacion proporcionada | Cuantizaciones GGUF del modelo base con proyector | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador se entrenó con un corpus muy pequeño (26 informes Word, un PDF y dos ejemplos), por lo que su generalización a otras cámaras, formatos o estilos legislativos es incierta.
- La única métrica publicada mide pérdida de predicción de texto; no acredita identificación de oradores, cifras, citas, transcripción ni lectura visual.
- El componente visual no fue entrenado y la prueba de OCR documentada se limita a una página renderizada; no es una evaluación exhaustiva.
- El reconocimiento de voz no está incluido: faster-whisper debe ejecutarse por separado y las alertas deben conservar el texto original de Whisper, atribuyéndolo a un orador solo cuando esté verificado.
- No se ha medido una sesión completa de monitoreo simultáneo con faster-whisper en el equipo de destino, por lo que el rendimiento en producción real es desconocido.
- El modelo base de 2B presenta riesgo de alucinación y de invención de hechos; el prompt de ejemplo insiste en «sin agregar hechos», lo que sugiere que el autor lo considera un riesgo real.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio no incluye los documentos fuente ni los JSONL de entrenamiento, lo que dificulta la reproducibilidad y la auditoría del adaptador.
- Licencia Apache 2.0 para base, cuantización y adaptador, según indica el autor; conviene verificar la visibilidad y condiciones del repositorio antes de un uso comercial.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Jotapex/qwen-monitoreo-legislativo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantización y proyector: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
