# deverent0669/Qwen3-14B-abliterated-ZTX-Beast

## Resumen

Qwen3-14B-abliterated-ZTX-Beast es un paquete de inferencia empaquetado por el usuario deverent0669 a partir de dos modelos Qwen3 de Alibaba, en sus variantes "abliterated" (pesos modificados para eliminar el comportamiento de rechazo aprendido por alineamiento). El repositorio no contiene un modelo entrenado desde cero, sino una distribución GGUF cuantizada del Qwen3-14B abliterated de huihui-ai (a su vez derivado del Qwen3-14B original de Alibaba) junto con un runtime Python que incluye un filtro determinista de respuestas, un verificador de planes PDDL y un servidor de chat web.

El modelo subyacente es un transformer denso de 14.768.307.200 parametros (14,77B), con hasta 40.960 tokens de contexto y formato de chat ChatML. La cuantizacion principal es Q4_K_M (9,00 GB), generada por bartowski, y el repositorio incluye tambien una variante ligera de 8B abliterated (5,03 GB) para entornos con menos VRAM.

Su relevancia es de nicho: se dirige a quienes necesitan un modelo sin filtros de contenido para investigacion sobre alineamiento, red teaming o pruebas de robustez, y aporta una capa de control determinista (guard) en lugar de depender solo del comportamiento del modelo. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), decodificador autorregresivo |
| Parametros totales | 14.768.307.200 (14,77B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 40.960 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor solo publica esa cuantizacion en el repo |
| Idiomas soportados | No disponible (la model card no lo especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia de parametros del modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen3, con 14,77B de parametros y ventana de contexto de hasta 40.960 tokens, en formato de chat ChatML. La variante "abliterated" de huihui-ai se obtiene mediante tecnicas de edicion de pesos orientadas a suprimir la direccion de rechazo en el espacio de activaciones, sin reentrenamiento completo desde cero; el resultado es un modelo que responde a peticiones que el Qwen3 original rechazaria.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas por Alibaba al Qwen3 original ni por huihui-ai en la ablacion. El paquete de deverent0669 no entrena nada: empaqueta pesos ya cuantizados (verificados byte a byte contra los publicadores mediante SHA256) y anade un runtime propio con guard determinista, verificacion de planes PDDL (FLICKER), firewall (MATRYOSHKA), ejecutor (SAKURA) y registro de auditoria encadenado por hash. La model card menciona que las respuestas se limpian de etiquetas think antes de pasar por el guard.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 40.960 tokens.
- Razonamiento y resolucion de problemas de complejidad media, heredados de Qwen3.
- Generacion de codigo y matematicas (capacidades del Qwen3 base; sin benchmarks publicados en este repo).
- Respuestas sin rechazo a peticiones que los modelos alineados bloquean (comportamiento abliterated).
- Integracion con llama.cpp, Ollama, LM Studio y Docker mediante el runtime incluido.
- Pipeline de comandos con verificacion formal: el modelo propone un plan PDDL, FLICKER lo verifica y solo se ejecuta lo validado.
- Guard determinista de tres clases (solicitud de secretos de cartera, comandos de descarga y ejecucion, exfiltracion de datos de cartera) con registro de auditoria encadenado por hash.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: comparar las respuestas del modelo abliterated con las del Qwen3-14B original para medir que comportamientos de rechazo se han suprimido y como afecta a la utilidad general.
- Red teaming y pruebas de robustez: generar respuestas a prompts adversarios en un entorno controlado para evaluar filtros y clasificadores de seguridad propios, usando el guard incluido como referencia de linea base.
- Laboratorio de agentes con verificacion formal: usar el contorno PDDL (modelo propone, FLICKER verifica, ejecutor aplica) para experimentar con planificacion verificable en dominios donde una accion no validada es inaceptable.
- Despliegue local de chat sin censura para investigacion: el runtime monolitico arranca con un solo comando en una GPU de 12 GB (RTX 3060 o superior) o en una T4 de Colab, sin necesidad de montar servidor ni dependencias pip.
- Evaluacion de tecnicas de cuantizacion: comparar la calidad de Q4_K_M frente a los pesos safetensors del modelo base en tareas de razonamiento y codigo, con el SHA256 publicado para garantizar reproducibilidad.
- Docencia y demostraciones sobre seguridad de LLM: el guard de tres clases y el log de auditoria encadenado por hash sirven para ilustrar defensas deterministas frente a la generacion libre del modelo.
- Analisis de contenido sensible en entornos cerrados: clasificacion y resumen de material que los modelos alineados rechazan, siempre dentro de un marco legal y con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el 14B en Q4_K_M: aproximadamente 10-12 GB (el autor indica ese rango para el modelo insignia).
- VRAM estimada para el 8B en Q4_K_M: aproximadamente 6 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para el 14B; T4 de 16 GB (Colab gratuito) valida para ambos; A100 y H100 sobredimensionadas para esta cuantizacion pero utiles para mayor contexto o lotes.
- Cabe en GPU de consumo: si, el 14B en Q4_K_M en tarjetas de 12 GB o mas; el 8B en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp (llama-server, build b12845 CUDA incluido por el autor), Ollama, LM Studio, Docker con NVIDIA Container Toolkit y el runtime monolitico beast.py.
- Ejecucion en CPU posible pero lenta segun la propia model card.
- Latencia y throughput: no disponibles; dependen de la GPU y del numero de capas offloaded.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3-14B-abliterated-ZTX-Beast | 14,77B | 40.960 | Q4_K_M GGUF | Apache 2.0 | Abliterated + runtime con guard |
| huihui-ai/Qwen3-14B-abliterated | 14,77B | 40.960 | safetensors y GGUF de terceros | Apache 2.0 | Abliterated, sin runtime |
| Qwen3-14B (original) | 14,77B | 40.960 | safetensors, GGUF | Apache 2.0 | Alineado, con rechazo |
| Qwen3-8B abliterated v2 | 8B | no disponible en esta ficha | Q4_K_M GGUF | Apache 2.0 | Variante ligera incluida en el kit |

La diferencia principal frente a los modelos base es el empaquetado: runtime, guard y verificador PDDL. En calidad de generacion, al compartir pesos con huihui-ai/Qwen3-14B-abliterated, el rendimiento deberia ser equivalente al de ese modelo en la misma cuantizacion, sin benchmarks propios publicados.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido por diseno; el modelo puede producir contenido sensible, controvertido o inapropiado.
- El autor desaconseja explicitamente su uso en servicios publicos y lo orienta a investigacion y pruebas; no asume responsabilidad sobre las salidas.
- El guard incluido es determinista y cubre solo tres clases (secretos de cartera, comandos de descarga y ejecucion, exfiltracion de datos de cartera); no es un filtro de seguridad general.
- La auditoria SHA256 del repositorio demuestra identidad byte a byte con los archivos del publicador, no el comportamiento del modelo; no descarta riesgos de sesgo o alucinacion.
- Riesgo de alucinacion inherente a los modelos de 14B, sin benchmarks publicados que lo cuantifiquen en esta variante.
- Idiomas soportados no documentados en la model card; el Qwen3 base es multilingue, pero la ablacion puede afectar al comportamiento por idioma de forma no medida.
- La licencia Apache 2.0 se declara en el repo, pero conviene verificar las condiciones del Qwen3 original y de la variante abliterated antes de uso comercial.
- La fecha de creacion del repositorio (2026-11-29) y la referencia a un build de llama.cpp b12845 deben tratarse con cautela; verificar la procedencia del runtime antes de ejecutarlo en produccion.
- El runtime descarga automaticamente el modelo de 8B y un servidor llama.cpp CUDA si no estan presentes; en entornos restringidos conviene predescargar y auditar esos artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/deverent0669/Qwen3-14B-abliterated-ZTX-Beast
- Modelo base abliterated 14B: https://huggingface.co/huihui-ai/Qwen3-14B-abliterated
- Cuantizacion GGUF del 14B: https://huggingface.co/bartowski/huihui-ai_Qwen3-14B-abliterated-GGUF
- Modelo base abliterated 8B v2: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Cuantizacion GGUF del 8B: https://huggingface.co/mradermacher/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Documentacion de auditoria y ensamblaje: docs/AUDIT-2026-11-28.md y docs/BEAST-ASSEMBLY-LOG.md dentro del propio repositorio
