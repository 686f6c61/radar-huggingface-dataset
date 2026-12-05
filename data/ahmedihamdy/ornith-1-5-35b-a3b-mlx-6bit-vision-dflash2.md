# ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH2

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH2 es una compilación cuantizada a 6 bits del modelo multimodal Ornith 1.5 35B A3B, empaquetada junto con su modelo borrador DFlash2 para decodificación especulativa, y distribuida en formato MLX para ejecución local en Apple Silicon. Lo publica el usuario ahmedihamdy como artefacto derivado, no como modelo original: los pesos proceden de Ornith-1.5-35B-A3B-MLX-6bit-vision (texto a 6 bits con enrutadores a 8 bits y torre de visión completa en bf16) y el borrador de jzinno/Ornith-1.5-35B-A3B-DFlash2. El resultado es un único repositorio de unos 30 GB que permite descargar modelo y borrador de una sola vez.

Arquitecturalmente es un transformer de mezcla de expertos (MoE) con 35.107.180.016 parámetros totales y aproximadamente 3B parámetros activos por token, activando 8 de sus 256 expertos en cada paso. Soporta hasta 262.144 tokens de contexto, procesa texto e imágenes (pipeline image-text-to-text), razona antes de responder y admite llamadas a herramientas. Su relevancia práctica está en que acerca un modelo de 35B con visión a equipos de consumo Apple: con unos 29,5 GB de memoria de modelo asignada funciona a velocidad plena en Macs de 48 GB o más, y con menos memoria recurre a offload parcial en SSD.

La licencia es "other" con nombre mit-and-apache-2.0, documentada en un fichero NOTICE aparte, y el modelo solo declara inglés como idioma. Está pensado para usarse con la aplicación Astronomical (macOS 14+, Apple silicon), que integra el árbol de borrador DFlash2 y expone una API local compatible con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tag qwen3_5_moe, multimodal con torre de visión |
| Parametros totales | 35.107.180.016 |
| Parametros activos | Aproximadamente 3B por token (8 de 256 expertos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits en pesos de texto y expertos, 8 bits en enrutadores, bf16 en la torre de visión (447M parámetros, 27 bloques) |
| Idiomas soportados | Inglés (declarado) |
| Licencia | other, nombre mit-and-apache-2.0 (detalle en NOTICE) |
| Formato de pesos | safetensors en formato MLX; repositorio de 30,1 GB (descarga de unos 28 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos por capa, de los que se activan 8 por token, lo que da unos 3B parámetros efectivos sobre un total de 35B. La torre de visión conserva los 27 bloques y 447M parámetros en precisión completa bf16, mientras que el cuerpo de texto va a 6 bits y los enrutadores a 8 bits. Esta compilación no reentrena ni recuantiza nada: cada fichero de pesos es el original de su revisión de origen, y el autor publica un astronomical-build.json con tamaño y SHA-256 de cada fichero para verificación. Como comprobación de compatibilidad entre torre y texto, se validaron 24 de 24 tensores de texto muestreados contra el modelo base y se verificó que el ancho de la torre y los tokens de imagen coinciden.

La innovación principal es la decodificación especulativa con árbol de borradores. El modelo DFlash2 propone 3 tokens por delante del actual, ramificando en alternativas donde no tiene confianza y profundizando donde sí la tiene; el modelo grande verifica las 4 filas del árbol en un solo paso y acepta las predicciones correctas, de modo que cada token aceptado es uno que el modelo grande no tuvo que generar por sí mismo. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta ficha.

## Capacidades

- Generación de texto y razonamiento previo a la respuesta (modo de razonamiento explícito).
- Comprensión de imágenes y texto combinados (image-text-to-text), con preguntas y respuestas sobre fotografías.
- Llamada a herramientas y function calling.
- Ejecución como agente de programación mediante lanzadores compatibles con Claude, Codex y OpenCode.
- Conversación multi-turno con hasta 262.144 tokens de contexto.
- Decodificación especulativa con árbol de borradores DFlash2 cuando el modelo y el borrador caben íntegros en memoria.
- API local compatible con los formatos de OpenAI y Anthropic para integrarse con clientes externos.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Asistente de programación local: se lanza con `astronomical launch claude`, `codex` u `opencode` sobre el modelo, de modo que un desarrollador en Mac puede tener un agente de código sin enviar código a la nube, aprovechando el tool calling y el contexto de 262.144 tokens para repositorios medianos.
- Análisis de documentos con imágenes: preguntas sobre capturas, diagramas o fotografías mediante `astronomical respond "..." --image foto.png`, usando la torre de visión en bf16 para preservar detalle en texto dentro de imagen.
- Atención al cliente privada: conversaciones multi-turno con contexto largo ejecutadas en local, donde el requisito de que nada salga del equipo encaja con la propuesta de Astronomical.
- Prototipado de agentes multi-paso: el soporte de llamadas a herramientas y la API compatible con OpenAI permiten conectar el modelo a frameworks de agentes existentes sin adaptadores.
- Investigación en decodificación especulativa: el repositorio incluye el borrador DFlash2 y su árbol de 3 tokens, lo que permite medir tasas de aceptación y ganancias de throughput en hardware Apple.
- Procesamiento por lotes en estaciones de trabajo Mac: con 48 GB o más de memoria se puede mantener el modelo cargado y servir peticiones sucesivas a través de la API local.
- Evaluación de cuantizaciones: sirve como punto intermedio entre la build de 8 bits (unos 8 GB más) y la OptiQ de 4 bits (unos 5 GB menos) para comparar calidad frente a tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de requisitos: unos 28 GB de disco, unos 29,5 GB de memoria de modelo para velocidad plena y necesidad de una Mac de 48 GB o más en la práctica. La decodificación con borrador requiere una GPU de la familia M5 para usar sus unidades matriciales; en Macs sin M5 o con límite de memoria inferior, el modelo decodifica un token a la vez como la build de 6 bits sin borrador.

## Requisitos de hardware

- Disco: aproximadamente 28 GB para la descarga, 30,1 GB de repositorio.
- Memoria para velocidad plena: unos 29,5 GB de memoria de modelo, configurable como "Maximum model RAM" en Astronomical; en la práctica, Mac con 48 GB o más.
- Aceleración del borrador: GPU de la familia M5 para aprovechar las unidades matriciales en los kernels de drafting.
- Sin M5 o con menos memoria: el modelo sigue funcionando con decodificación token a token; por debajo del umbral, Astronomical mantiene parte de los expertos en SSD y los lee bajo demanda, con mayor latencia.
- Despliegue: aplicación Astronomical para macOS 14 o posterior (Apple silicon) y su CLI `astronomical`; también accesible mediante API local compatible con OpenAI y Anthropic.
- No aplica a GPU NVIDIA: el formato es MLX y el objetivo es Apple Silicon; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles; dependen del chip y de si el borrador está activo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH2 | 35B totales, ~3B activos | 262.144 | Sí, torre bf16 | 6 bits + borrador | other (mit-and-apache-2.0) | MLX, Astronomical |
| Ornith-1.5-35B-A3B-MLX-8bit-vision-DFLASH2 | 35B totales, ~3B activos | 262.144 | Sí | 8 bits + borrador | other | MLX, unos 8 GB más |
| Ornith-1.5-35B-A3B-OptiQ-DFLASH2-4bit | 35B totales, ~3B activos | 262.144 | No indicado | 4 bits + borrador | other | MLX, unos 5 GB menos |
| Ornith-1.5-35B-A3B-MLX-6bit-vision (base) | 35B totales, ~3B activos | 262.144 | Sí | 6 bits, sin borrador | other | MLX |

Las tres alternativas son variantes del mismo modelo base; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas ni frente a modelos de otros autores.

## Limitaciones y advertencias

- Solo declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Es un artefacto derivado de terceros: la licencia "other" con nombre mit-and-apache-2.0 exige revisar el fichero NOTICE antes de cualquier uso comercial.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- La decodificación especulativa solo funciona con el modelo y el borrador íntegros en memoria; sin M5 o con menos RAM se pierde la ganancia y la latencia aumenta.
- El offload de expertos a SSD degrada el rendimiento de forma notable; no es apto para Macs con memoria muy limitada si se requiere interactividad.
- Formato exclusivamente MLX: no hay pesos GGUF ni safetensors estándar para GPU NVIDIA, lo que limita el despliegue en servidores convencionales.
- El repositorio tiene 125 descargas y 0 likes en el momento de la consulta, con creación en noviembre de 2026; la validación comunitaria es escasa.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH2
- Modelo base (6 bits con visión): https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision
- Borrador DFlash2: https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- Variante de 8 bits: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision-DFLASH2
- Variante OptiQ de 4 bits: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-OptiQ-DFLASH2-4bit
- Fichero de licencia NOTICE: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH2/blob/main/NOTICE
- Astronomical (web): https://getastronomical.com/
- Astronomical (descargas): https://github.com/aosama/astronomical/releases/latest
- API local de Astronomical: https://getastronomical.com/local-api.html
