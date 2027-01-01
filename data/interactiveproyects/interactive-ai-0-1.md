# Interactiveproyects/Interactive-AI-0.1

## Resumen

Interactive AI 0.1 no es un modelo de lenguaje en sentido estricto, sino un paquete distribuido como archivo ejecutable de Python (`.pyz`) para Linux x86-64 que empaqueta un entorno local de IA con Ollama, DeepSeek Harness, modelos Qwen y DeepSeek, visión por ordenador y reconocimiento de voz. Lo publica el usuario Interactiveproyects en Hugging Face el 31 de diciembre de 2026, con un tamaño de repositorio de 9.0 GB y licencia genérica "other".

El paquete se descarga por partes (`Interactive-AI-0.1.part-*`), se ensambla en un único `.pyz` y se ejecuta con Python 3, requiriendo Ollama y herramientas de escritorio de Linux compatibles. La interfaz incluida permite interactuar por voz (pulsar Enter para hablar, decir «pausa» para detener la escucha) y controlar el escritorio, con dependencias del compositor Wayland.

Su relevancia es limitada: no aporta arquitectura, pesos propios ni benchmarks, y su interés radica en ser una distribución llave en mano que integra varios modelos de terceros bajo una única licencia agregada. Los pesos y licencias reales corresponden a los componentes Qwen, DeepSeek y Ollama incluidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de distribución; incluye modelos Qwen y DeepSeek de terceros) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (consulta las licencias incluidas de cada componente) |
| Formato de pesos | Paquete ejecutable `.pyz` con partes `.part-*` y archivo `SHA256SUMS`; pesos internos gestionados por Ollama |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación como RLHF o DPO. La model card describe únicamente un flujo de descarga, verificación de integridad mediante `SHA256SUMS` y arranque del paquete con `python3 Interactive-AI-0.1.pyz`.

El componente de inferencia es Ollama, que a su vez ejecuta modelos Qwen y DeepSeek cuyas arquitecturas y cuantizaciones concretas no se especifican en la documentación disponible. El paquete añade capas de orquestación (DeepSeek Harness), visión artificial y reconocimiento de voz.

## Capacidades

- Paquete local autoejecutable para Linux x86-64 distribuido como archivo `.pyz`.
- Inferencia con modelos Qwen y DeepSeek a través de Ollama.
- Orquestación mediante DeepSeek Harness.
- Capacidades de visión por ordenador.
- Reconocimiento de voz interactivo: pulsar Enter para hablar y decir «pausa» para detener la escucha.
- Control del escritorio mediante herramientas del sistema y del compositor Wayland.
- Ejecución de acciones generadas por los modelos, con advertencia explícita de que pueden contener errores.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento estructurado ni modo thinking propias del paquete.

## Casos de uso

- Asistente de voz local en escritorio Linux: el paquete integra reconocimiento de voz y modelos en Ollama, de modo que se puede mantener una sesión por voz sin enviar datos a servicios en la nube, activando la escucha con Enter y deteniéndola con la palabra «pausa».
- Automatización básica de escritorio en Wayland: la combinación de DeepSeek Harness y modelos genera y ejecuta acciones sobre el entorno gráfico, útil para tareas repetitivas como abrir aplicaciones o manipular ventanas.
- Análisis de imágenes en local: el componente de visión permite clasificar o describir capturas de pantalla y fotografías sin conexión externa.
- Pruebas de evaluación interna de modelos Qwen y DeepSeek: un único paquete de 9 GB permite comparar respuestas de ambos modelos en un entorno reproducible.
- Distribución de entornos de IA a equipos sin acceso a internet: el formato `.pyz` con suma de verificación SHA256 simplifica la instalación en máquinas aisladas y auditables.
- Prototipado de asistentes multimodales (voz, visión y texto) para equipos de investigación que necesiten una base sobre la que añadir funcionalidades propias en Python 3.
- Montaje de laboratorio para estudiar el control de escritorio mediante LLM en Linux, dado que el paquete expone las herramientas y el compositor Wayland como dependencias explícitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto, ni tampoco cifras de latencia o throughput para los modelos Qwen y DeepSeek empaquetados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende de los modelos Qwen y DeepSeek concretos cargados por Ollama y de la cuantización elegida, que no se documentan).
- GPU recomendadas: no disponibles por parte del autor. Al ejecutarse sobre Ollama, funciona con GPU NVIDIA compatibles con CUDA, GPU AMD con ROCm y GPU Intel, así como en modo solo CPU.
- Ejecución en GPU de consumo: no confirmada para ningún modelo por falta de datos; el repositorio ocupa 9.0 GB, por lo que el paquete completo cabe en disco sin problemas en cualquier equipo, pero la carga en VRAM depende de cada modelo.
- Opciones de despliegue: Ollama (único backend documentado) sobre Linux x86-64 con Python 3; requiere micrófono configurado para la función de voz y herramientas de escritorio compatibles con Wayland para el control del escritorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Paquete | Contenido | Tamaño de repo | Licencia | Plataforma | Benchmarks |
|---|---|---|---|---|---|
| Interactive AI 0.1 | Ollama + DeepSeek Harness + Qwen + DeepSeek + visión + voz | 9.0 GB | other | Linux x86-64 | No disponibles |
| Ollama (distribución oficial) | Ejecutor de modelos locales | Según modelos | MIT | Linux, macOS, Windows | No aplica |
| LM Studio | Interfaz de escritorio para modelos GGUF | Según modelos | Propietaria | Linux, macOS, Windows | No aplica |
| Jan | Cliente de escritorio para modelos locales | Según modelos | Apache 2.0 | Linux, macOS, Windows | No aplica |

La comparativa se limita al formato de distribución; no hay datos públicos para comparar el rendimiento intrínseco de los modelos Qwen o DeepSeek empaquetados frente a sus versiones canónicas.

## Limitaciones y advertencias

- No es un modelo propio: los pesos reales pertenecen a Qwen y DeepSeek, con licencias independientes que deben revisarse por separado antes de cualquier uso comercial.
- La licencia del paquete es «other» sin detalle de términos, lo que introduce incertidumbre sobre las restricciones de redistribución o uso.
- La generación y ejecución de acciones sobre el escritorio «pueden cometer errores», según el propio autor: riesgo de ejecución de comandos no deseados con acceso al sistema del usuario.
- El control del escritorio depende de herramientas y del compositor Wayland disponibles; no funciona de forma fiable fuera de ese entorno o en compositores no compatibles.
- No se documentan sesgos, idiomas soportados ni comportamiento frente a alucinaciones; los riesgos son los inherentes a los modelos Qwen y DeepSeek subyacentes.
- Requiere Python 3, Ollama y micrófono activo para la función de voz; no se especifican versiones mínimas ni rutas de configuración.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en producción.
- La integridad del paquete debe verificarse manualmente con `sha256sum -c SHA256SUMS`: un ensamblado incorrecto de las partes `.part-*` produce un `.pyz` corrupto.

## Enlaces

- Hugging Face: https://huggingface.co/Interactiveproyects/Interactive-AI-0.1
- Ollama: https://ollama.com
- Qwen (organización): https://huggingface.co/Qwen
- DeepSeek (organización): https://huggingface.co/deepseek-ai
- Documentación de Python para archivos zipapp (`.pyz`): https://docs.python.org/3/library/zipapp.html
