# AtomicChat/Ling-3.0-flash-GGUF

## Resumen

Ling-3.0-flash-GGUF es la versión cuantizada en formato GGUF del modelo Ling-3.0-flash, desarrollado originalmente por inclusionAI y redistribuido por AtomicChat. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 124.414 millones de parámetros totales y 5.100 millones de parámetros activos, lo que permite una inferencia sustancialmente más económica que un modelo denso de tamaño equivalente. La arquitectura combina atención lineal híbrida mediante bloques KDA (35 bloques intercalados 5:1 con 7 bloques MLA con compuertas) sobre una capa MoE de 512 expertos.

La aportación principal de este repositorio no es el modelo en sí, sino el método de cuantización: AtomicChat aplica una distribución manual de bits denominada AD (Atomic Dynamic) que, según los datos publicados por el autor, reduce la divergencia KL media entre un 31 % y un 41 % respecto a los presets estándar de `llama-quantize` con el mismo tamaño de archivo. El repositorio publica asimismo las mediciones crudas y los ficheros de control (`*_STOCK` y `*_FLAT`) para que la afirmación sea verificable.

Su relevancia destaca ahora porque los archivos requieren una compilación específica de llama.cpp con correcciones sobre el soporte `bailingmoe3` (build TurboQuant, release `b10269-1.5.1` o posterior), y porque la model card documenta una escalera de cuantizaciones desde 32,4 GB hasta 89,4 GB que permite ejecutar el modelo en equipos de consumo y estaciones con 48-128 GB de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con atención lineal híbrida: 35 bloques KDA intercalados 5:1 con 7 bloques MLA con compuertas, sobre 512 expertos |
| Parámetros totales | 124.414.211.552 (≈124 B) |
| Parámetros activos | 5,1 B |
| Longitud de contexto | No disponible de forma explícita en la información; el ejemplo de CLI usa `-c 32768` |
| Tipos de cuantización | GGUF en cuantizaciones AD (Atomic Dynamic): AD-Q5_K_M, AD-Q4_K_S, AD-IQ4_XXS, AD-IQ3_M, AD-IQ2_M, AD-IQ1_S; además de ficheros de control `*_STOCK` y `*_FLAT` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con imatrix; plantilla de chat incluida en el GGUF |
| Precisión de componentes especiales | Router (`ffn_gate_inp`) y sesgo de expertos en F32; atención, compuertas KDA y experto compartido en Q8_0; `output` en F16 |
| Tamaño del repositorio | 2.339,4 GB |
| Repositorio base | inclusionAI/Ling-3.0-flash |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un MoE de 124 B de parámetros totales con 5,1 B activos por token. La espina dorsal combina dos mecanismos de atención: 35 bloques KDA (atención lineal) intercalados en proporción 5:1 con 7 bloques MLA con compuertas, es decir, 42 bloques en total. La capa MoE consta de 512 expertos. Los expertos enrutados representan el 97,1 % de los pesos, lo que concentra la pérdida de precisión de la cuantización en esa parte mientras el resto se mantiene a alta precisión por un coste aproximado de 4 GB.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco documenta innovaciones de entrenamiento específicas más allá de la propia arquitectura híbrida KDA/MLA. La cuantización AD distribuye los bits intencionadamente en tres ejes: por rol del tensor (router y sesgo en F32, atención y compuertas en Q8_0, capa de salida en F16), por proyección (más bits a `down_proj` que a `gate/up`, por ser la mitad más sensible del SwiGLU) y por profundidad (más bits a los bloques MoE de los bordes, 2, 3, 39, 40 y 41, que a los centrales).

## Capacidades

- Generación de texto conversacional en un solo turno y en conversaciones multi-turno.
- Modo de razonamiento explícito ("thinking mode"), incluido en la plantilla de chat embebida en el GGUF.
- Llamada a herramientas (tool calling / function calling) según la plantilla de chat incluida.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en los metadatos del repositorio).
- Ejecución local mediante llama.cpp.
- Soporte multilingüe: no disponible en la información proporcionada.
- Capacidades de visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con el archivo AD-Q5_K_M (89,4 GB) en un Mac Studio o dos RTX 4090, el modelo ofrece 124 B de capacidad con 5,1 B activos por token, lo que permite conversaciones fluidas sin depender de la nube para datos sensibles.
- Agente con llamada a herramientas en local: la plantilla de chat del GGUF incluye tool calling, por lo que puede integrarse en un bucle de agente que consulte APIs internas o ejecute funciones del sistema sin tráfico saliente.
- Generación asistida de código en un IDE con backend propio: el modo de razonamiento y la ventana de contexto configurable (el ejemplo usa 32.768 tokens) permiten dar contexto de repositorio y mantener el modelo en equipos con 64-96 GB de memoria.
- Evaluación de cuantizaciones para ingeniería de producto: los ficheros de control `*_STOCK` y `*_FLAT` y las métricas KL publicadas permiten auditar si el ahorro de memoria elegido degrada la tarea concreta antes de desplegar en producción.
- Investigación sobre métodos de cuantización: el repositorio sirve como caso de estudio reproducible al comparar la colocación por rol, proyección y profundidad frente al preset automático de llama-quantize sobre el mismo tamaño de archivo.
- Servicio de chat en estaciones con una H100 o A100 de 80 GB: el archivo AD-IQ4_XXS ocupa 69,3 GB y deja margen para la caché de contexto, con una KL media de 0,0329.
- Procesamiento por lotes en equipos de CPU o Apple silicon: existe un archivo `llama-turboquant-macos-arm64` y otro `-cpu` que permiten ejecutar la cuantización AD aunque el rendimiento sea menor.
- Servicio multi-turno con contexto largo: al ser un MoE de 5,1 B activos, el coste por token es bajo respecto al total de parámetros, lo que hace viable mantener sesiones largas dentro de una huella de memoria fija.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares). Sí publica métricas de calidad de cuantización medidas como divergencia KL media frente a BF16, junto con la memoria recomendada y el tamaño del archivo:

| Memoria | Archivo | Tamaño | KL media |
|---|---|---:|---:|
| 128 GB (Mac Studio, 2x 4090) | AD-Q5_K_M | 89,4 GB | 0,0242 |
| 96 GB | AD-Q4_K_S | 74,2 GB | 0,0318 |
| 80 GB (H100, A100) | AD-IQ4_XXS | 69,3 GB | 0,0329 |
| 64 GB | AD-IQ3_M | 62,2 GB | 0,0481 |
| 48 GB | AD-IQ2_M | 49,1 GB | 0,0882 |
| 32 GB | AD-IQ1_S | 32,4 GB | 0,2452 |

El autor indica que, a igual tamaño, su diseño AD queda entre un 31 % y un 41 % más cerca de BF16 que lo que produce `llama-quantize` de forma automática. Esa afirmación se apoya en las mediciones publicadas en `AtomicChat/Ling-3.0-flash-GGUF-metrics`.

## Requisitos de hardware

- VRAM/memoria unificada estimada: desde 32 GB con AD-IQ1_S (último recurso, la KL media sube a 0,2452) hasta 128 GB con AD-Q5_K_M (opción por defecto recomendada).
- Es necesario dejar margen por encima del tamaño del archivo, porque pesos y caché de contexto comparten memoria del sistema.
- GPU recomendadas: H100 o A100 de 80 GB para AD-IQ4_XXS (69,3 GB); Mac Studio con 128 GB o dos RTX 4090 para AD-Q5_K_M; DGX Spark con archivo arm64 CUDA.
- Cabe en GPU de consumo: RTX 4090 única solo con cuantizaciones muy agresivas o por debajo de 24 GB no hay nivel listo (el mínimo documentado es 32 GB); con dos RTX 4090 cubre el escalón de 128 GB.
- Opciones de despliegue: llama.cpp con build TurboQuant de AtomicBot (release `b10269-1.5.1` o posterior), con binarios para Linux x64 CUDA 13.3 o 12.4, Linux arm64 CUDA (DGX Spark), ROCm, Vulkan, CPU, macOS Apple silicon y Windows x64 CUDA. La plantilla de chat se carga con `--jinja`.
- Parámetros de muestreo recomendados por los autores: `temperature 0.6`, `top_p 0.95`, `top_k 20`.
- Intel GPUs no están cubiertas: no hay archivo SYCL y esa ruta exigiría compilar desde fuentes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Ling-3.0-flash (GGUF AD) | inclusionAI/Ling-3.0-flash (BF16) | Presets estándar llama-quantize (`*_STOCK`) |
|---|---|---|---|
| Parámetros totales | ≈124 B | ≈124 B | ≈124 B |
| Parámetros activos | 5,1 B | 5,1 B | 5,1 B |
| Arquitectura | MoE híbrido KDA + MLA, 512 expertos | Idéntica | Idéntica |
| Tamaño de pesos | 32,4–89,4 GB según nivel AD | No disponible | Igual o cercano al nivel AD equivalente |
| Calidad (KL frente a BF16) | 0,0242–0,2452 | Referencia (0) | 31–41 % peor que AD a igual tamaño, según el autor |
| Licencia | MIT | MIT | MIT |
| Requisitos de ejecución | Build TurboQuant de llama.cpp | Formato original (no GGUF) | llama.cpp upstream |

No se han encontrado en la información proporcionada comparativas con otros modelos de terceros de tamaño o categoría similares; los únicos puntos de comparación documentados son el modelo base en BF16 y los ficheros de control del propio autor.

## Limitaciones y advertencias

- Los archivos requieren una build TurboQuant de llama.cpp con correcciones al soporte `bailingmoe3`; con llama.cpp upstream pueden aparecer defectos no documentados.
- Los tests documentados por el autor cubren el flujo por línea de comandos, no la compatibilidad con la aplicación Atomic Chat.
- Los niveles por debajo de AD-IQ2_M degradan la calidad de forma sustancial: la KL media pasa de 0,0882 a 0,2452 en AD-IQ1_S, que el autor califica como "último recurso, espera daño real".
- Los ficheros sin prefijo `AD-` (`*_STOCK`, `*_FLAT`) son controles de verificación y no deben usarse en producción.
- No hay datos publicados de sesgos, idiomas soportados, benchmarks estándar de tareas ni rendimiento en throughput/latencia en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el modo de razonamiento no elimina este riesgo.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; conviene verificar la licencia del modelo base inclusionAI/Ling-3.0-flash de forma independiente.
- El repositorio ocupa 2.339,4 GB por contener todos los niveles y los controles; descargar solo el archivo necesario.
- En cuantizaciones de 2 bits o menos, el enrutado de expertos puede verse afectado si se usan herramientas distintas de las del build TurboQuant, ya que el router se mantiene en F32 para evitar justamente ese fallo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Ling-3.0-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Métricas de cuantización: https://huggingface.co/datasets/AtomicChat/Ling-3.0-flash-GGUF-metrics
- Release de llama.cpp TurboQuant: https://github.com/AtomicBot-ai/atomic-llama-cpp-turboquant/releases/b10269-1.5.1
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X/Twitter: https://x.com/atomic_chat_hq
- API externa: https://aimlapi.com/models/ling-3-0-flash
