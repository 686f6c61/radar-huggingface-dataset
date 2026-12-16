# gokaygokay/qwen-9b-shader

## Resumen

Qwen 9B Shader (V23) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario gokaygokay. Resuelve una tarea muy concreta: convertir una descripción textual de una escena en inglés en un fragment shader completo de WebGL2 (GLSL ES 3.00) animado, generado en una sola pasada y listo para ejecutarse en navegador.

El adaptador tiene 160.432.128 parámetros (642 MB en FP32, rank 64, alpha 128) y se distribuye en formato safetensors para la librería peft. El modelo base Qwen3.5-9B no se incluye en el repositorio (0,6 GB totales) y debe descargarse por separado. La propuesta es relevante para el nicho de creative coding y generación de shaders procedurales, donde las herramientas de texto a código rara vez garantizan salidas ejecutables en un visor WebGL2 sin texturas y con bucle de tres segundos.

La licencia del adaptador, el código de inferencia y el visor es MIT, mientras que los pesos base de Qwen3.5-9B mantienen su licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B |
| Parámetros totales | 160.432.128 parámetros del adaptador (modelo base no disponible) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (adaptador en FP32; el modelo base se carga en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (adaptador); Apache 2.0 (pesos base Qwen3.5-9B) |
| Formato de pesos | safetensors (PEFT LoRA); adapter_config.json + adapter_model.safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT con rank 64 y alpha 128, acoplado a las capas de lenguaje del modelo base Qwen/Qwen3.5-9B (commit `c20223623`). El runner utiliza la clase `Qwen3_5ForConditionalGeneration` para que el adaptador se adhiera a las capas esperadas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es la especialización en una interfaz GLSL muy restringida: el prompt pide GLSL ES 3.00 con marco 4:3, bucle de tres segundos, sin texturas y con los uniforms `uResolution`, `uTime` y la salida `fragColor`. La generación se realiza en una sola pasada con decodificación configurada a temperatura 0.30, top-p 0.96, top-k 32, semilla 552, límite de 7.168 tokens nuevos y plantilla de chat con instrucción de sistema y razonamiento desactivado (etiquetas think desactivadas).

## Capacidades

- Generación de fragment shaders GLSL ES 3.00 completos a partir de descripciones de escenas en inglés.
- Salida ejecutable en WebGL2 con interfaz de uniforms predefinida (`uResolution`, `uTime`, `fragColor`).
- Generación en una sola pasada, sin refinamiento iterativo obligatorio.
- Soporte de escenas animadas con bucle de tres segundos por defecto.
- Generación de código procedural sin texturas externas.
- Control de reproducibilidad mediante semilla configurable (`--seed`).
- Verificación de integridad de los archivos del adaptador por SHA-256 (`--verify-only`).
- Visor HTML offline incluido para inspeccionar, editar y ejecutar los shaders generados.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Generación de fondos animados para sitios web: el modelo produce un fragment shader WebGL2 que puede incrustarse directamente en una página para crear fondos procedurales animados sin dependencias externas, gracias a la interfaz de uniforms fija que el visor ya espera.
- Prototipado rápido de escenas para creative coding: un artista describe una escena en inglés y obtiene GLSL editable en una sola pasada, con la posibilidad de ajustar iluminación y parámetros manualmente en el visor.
- Educación en gráficos por computador: los shaders generados sirven como ejemplos comentables de GLSL ES 3.00, con interfaz estándar y bucle temporal, útiles para enseñar uniforms, coordenadas y funciones de ruido.
- Generación de visuales para demos y presentaciones: escenas como auroras, lava o paisajes volcánicos se generan y reproducen localmente en el visor offline sin Python ni pesos del modelo, lo que facilita compartir resultados.
- Integración en pipelines de contenido generativo: el script `generate.py` permite invocar el modelo desde línea de comandos con prompts y semillas, encajando en flujos automatizados que produzcan variantes de una misma escena.
- Exploración de variaciones creativas: cambiando el ángulo de la descripción o la semilla se obtienen shaders alternativos para una misma idea, útil para iterar sobre composiciones antes de fijar una versión final.
- Evaluación de calidad de código generado: el runner guarda la respuesta en bruto aunque necesite corrección, lo que permite auditar fallos de compilación y comparar prompts en un banco de pruebas propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una comprobación de desarrollo cualitativa: con 30 prompts de paisaje y una generación por prompt, 29 shaders compilaron y se renderizaron; una revisión visual subjetiva clasificó 15 como coincidencias cercanas, 13 como coincidencias parciales y una como fallo. Un shader no compiló. Estos datos no constituyen benchmarks estandarizados.

## Requisitos de hardware

- El adaptador LoRA ocupa 642 MB en FP32 y no requiere GPU por sí mismo; el coste real proviene del modelo base Qwen3.5-9B cargado en BF16.
- La configuración de referencia del autor utiliza una NVIDIA RTX PRO 6000 de 96 GB con soporte nativo de BF16.
- Se recomienda una GPU NVIDIA con soporte nativo de BF16; no se especifican requisitos mínimos de VRAM para el modelo base.
- No se confirma que quepa en GPU de consumo; no disponible.
- Opciones de despliegue documentadas: script `generate.py` en Python 3.12 con PEFT y la clase `Qwen3_5ForConditionalGeneration`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- El visor `viewer.html` funciona offline en cualquier navegador con WebGL2, sin Python ni pesos del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La tabla siguiente recoge únicamente los datos disponibles del propio adaptador y de su base:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 9B Shader (V23) | LoRA sobre Qwen3.5-9B | 160.432.128 (adaptador) | No disponible | MIT (adaptador) / Apache 2.0 (base) | Hugging Face, repo de 0,6 GB |
| Qwen/Qwen3.5-9B | Modelo base | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de texto a shader | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador solo está entrenado y etiquetado para inglés; los prompts en otros idiomas no están soportados oficialmente.
- Riesgo de alucinación visual: cielos y reflejos pueden resultar convincentes mientras falta la forma del terreno solicitada (por ejemplo, un prompt de glaciar produjo crestas soleadas con poco hielo visible).
- Prompts similares tienden a producir trayectorias de cámara y funciones auxiliares parecidas, lo que reduce la diversidad de las salidas.
- Los shaders generados pueden contener bucles costosos que bloqueen la GPU; el autor recomienda revisar el código antes de ejecutarlo.
- La comprobación de desarrollo mostró un shader que no compiló de 30, por lo que conviene validar la compilación en producción.
- El muestreo, el tamaño de lote y el hardware pueden alterar el resultado incluso con la misma semilla.
- El modelo base no se incluye en el repositorio y debe descargarse por separado; el repositorio puede requerir autenticación con `hf auth login`.
- La licencia MIT cubre el adaptador, el código de inferencia y el visor; los pesos base de Qwen3.5-9B retienen Apache 2.0 y deben cumplirse sus términos.
- No se documentan sesgos conocidos ni límites de contexto del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gokaygokay/qwen-9b-shader
- Repositorio GitHub: https://github.com/gokayfem/qwen-9b-shader
- Visor WebGL2: https://huggingface.co/gokaygokay/qwen-9b-shader/resolve/main/viewer.html?download=true
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Archivos del repositorio: https://huggingface.co/gokaygokay/qwen-9b-shader/tree/main
- Configuración de inferencia: https://huggingface.co/gokaygokay/qwen-9b-shader/blob/main/shader.json
- Licencia: https://huggingface.co/gokaygokay/qwen-9b-shader/blob/main/LICENSE
