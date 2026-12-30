# DarkKitsune/NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored es un empaquetado en un unico archivo `.basalt` de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de `botBehavior/NemoChonk-Nano-95B-A7B-Heterosis`, a su vez una variante con el rechazo ablacionado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, tambien conocido como Mistral-5-Nano-Preview. Lo publica el usuario DarkKitsune en Hugging Face el 22 de diciembre de 2026.

El modelo tiene 95.000 millones de parametros totales con 7.000 millones activos por token (de ahi la nomenclatura A7B), una ventana de contexto entrenada de 1.048.576 tokens, soporte multimodal de imagen y texto (codificador Pixtral), modo de razonamiento con etiquetas think y capacidad de agentes y de llamada a herramientas. La cuantizacion es un UD-Q3_K_XL de alta precision con mezcla de MXFP4, IQ3_S e IQ3_XXS para los expertos, imatrix propia y pesos densos, vision y MTP en MXFP8 nativo, disenada para caber en configuraciones de VRAM reducida sin perder apenas calidad en codigo y razonamiento.

Es relevante ahora porque permite ejecutar localmente un MoE de casi 100.000 millones de parametros con 1 millon de contexto en una GPU de consumo de 12 GB (con descarga de expertos a RAM), gracias al formato Basalt/Basalt-Ada, cuantizacion agresiva pero calibrada, y un drafter MTP integrado para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion densa y MTP (Multi-Token Prediction) para decodificacion especulativa; variante Mistral-5-Nano y codificador de vision Pixtral |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | 1.048.576 tokens (entrenados; 1M) |
| Tipos de cuantizacion | UD-Q3_K_XL con MXFP4 (43 de 56 matrices de expertos del tronco), IQ3_S (9 proyecciones down), IQ3_XXS (4 proyecciones down); densos, vision y MTP en MXFP8 nativo; KV cache en FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | `.basalt` (archivo unico, cargable en Basalt y Basalt-Ada); origen basado en GGUF/UD-Q3_K_XL de Unsloth |
| Repositorio | 56,8 GB |
| Pipeline | image-text-to-text (multimodal imagen-texto) |
| Descargas / likes | 1340 / 2 |
| Fecha | Creado 2026-12-22, actualizado 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de tipo transformer con 95B de parametros totales de los que solo 7B se activan por token, lo que reduce el coste de inferencia a algo cercano a un modelo de 7B a cambio de ocupar memoria para todos los pesos. Incorpora un modulo MTP (Multi-Token Prediction) que actua como drafter interno para decodificacion especulativa, y un codificador de vision Pixtral que convierte el pipeline en multimodal de imagen a texto. La ventana de contexto entrenada alcanza 1.048.576 tokens, lo que permite tareas de agente y razonamiento de largo alcance sin reconstruir el historial.

Este pack concreto es una cuantizacion de `botBehavior/NemoChonk-Nano-95B-A7B-Heterosis`, que a su vez deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral-5-Nano-Preview). El autor aplica la configuracion UD-Q3_K_XL de Unsloth con un matiz tecnico: mantiene 43 de las 56 matrices de expertos del tronco en MXFP4 exacto (28 up y 15 down), cuantiza 9 proyecciones down a IQ3_S y 4 a IQ3_XXS usando una imatrix nueva calibrada con mezcla de wiki, web, codigo, matematicas, negocio, documentos y tokens propios de sesiones de agente con contexto largo (incluidos tokens de control ChatML). Los tensores densos, de vision y de MTP se copian en su MXFP8 nativo desde los safetensors originales en lugar de usar Q6_K/Q8_0, evitando el round-trip con perdida. Ademas, la variante "Heterosis" esta ablacionada para reducir el rechazo (uncensored) y admite niveles de esfuerzo de razonamiento `low`, `high` y `max`. No se dispone de informacion detalada sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto en ingles con razonamiento de multiplos pasos.
- Razonamiento extenso con etiquetas think y niveles de esfuerzo configurables (low, high, max).
- Generacion de codigo y tareas de programador, con soporte de llamada a herramientas (tool calling).
- Flujos de agente con planificacion y acciones encadenadas.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante codificador Pixtral activado con `--vision dynamic`.
- Contexto largo de hasta 1.048.576 tokens para conversaciones, documentos y sesiones de agente.
- Decodificacion especulativa mediante drafter MTP integrado (`--spec 4`).
- Capacidad multilingue limitada: solo ingles segun los metadatos.
- Variante ablacionada (uncensored) que reduce el rechazo en contenidos considerados sensibles.

## Casos de uso

- Agente de codigo en un IDE o pipeline CI/CD: el modelo puede editar ficheros, invocar herramientas y planificar cambios en repositorios grandes gracias al contexto de 1M tokens y al soporte de tool calling; su cuantizacion conserva calidad de programacion segun el autor.
- Atencion al cliente o asistencia tecnica especializada: gestiona conversaciones multi-turno muy largas con 1M de tokens de contexto, lo que permite arrastrar historiales completos de tickets y documentacion tecnica sin perder informacion.
- Analisis de repositorios o bases de codigo extensas: procesa miles de ficheros en una sola sesion para responder preguntas, identificar dependencias o resumir arquitecturas, aprovechando el contexto nativo de 1M.
- Procesado de documentos con imagenes: gracias al pipeline image-text-to-text y al codificador Pixtral puede extraer datos de facturas, formularios o capturas y responder preguntas combinando texto e imagen.
- Automatizaciones de agente con razonamiento profundo: el nivel `max` de esfuerzo de razonamiento permite tareas de planificacion compleja, escritura de scripts y ejecucion de llamadas a API.
- Despliegue local en estaciones de trabajo con VRAM limitada: con 12 GB de GPU y RAM del sistema suficiente se puede servir con Basalt-Ada (cargando 49,7 GiB en unos 5 minutos y obteniendo 21-25 tok/s con MTP), lo que habilita uso privado de un MoE de 95B sin nube.
- Experimentacion en investigacion sobre cuantizacion MoE extrema: su composicion MXFP4/IQ3_S/IQ3_XXS y su imatrix propia lo convierten en referencia para estudiar perdida de calidad a muy baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que los pesos densos ocupan aproximadamente 4,3 GiB en una GPU de 12 GB; el paquete completo ocupa 49,7 GiB entre VRAM y RAM, y los expertos se mueven dinamicamente segun la cache configurada.
- Recomendaciones de memoria: 64 GB o mas de VRAM/RAM combinadas; 128 GB para una experiencia comoda; en tarjetas de 12 GB se cachean por ejemplo 46 de 512 expertos por capa con 512K de contexto.
- GPU probada: RTX 4070 SUPER de 12 GB con Basalt-Ada v0.10.0-ada.2; con GPUs mayores (RTX 4090 24 GB, A100 40/80 GB, H100 80 GB) puede aumentarse el porcentaje de expertos en VRAM y reducir el trafico PCIe.
- Cabe en GPU de consumo? Si, con tarjetas de 12 GB o mas (RTX 4070 SUPER o superior) usando descarga de expertos a RAM; con 24 GB cabe una fraccion mayor de expertos en VRAM.
- Opciones de despliegue: `basalt serve` (formato `.basalt`) o configuracion JSON equivalente en Basalt y Basalt-Ada; el modelo base acepta GGUF/llama.cpp y vLLM/TGI en sus versiones GGUF o safetensors, aunque el pack proporcionado esta pensado para el runtime Basalt.
- Latencia y throughput: 21-25 tokens/s en decodificacion con MTP activo en una RTX 4070 SUPER de 12 GB; la carga tarda alrededor de 5 minutos.
- Parametros recomendados de ejecucion: `--max-context 1048576 --kv fp8 --vision dynamic --spec 4 --vram-reserve-mib 512`; muestreo con temperatura 1.0, top_p 1.0, min_p 0.005, opcionalmente presence_penalty 0.10 y repetition_penalty 1.02.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Vision | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heterosis UD-Q3_K_XL (este) | 95B / 7B MoE | 1.048.576 | Si (Pixtral) | No disponible | `.basalt` en Hugging Face | Cuantizado MXFP4/IQ3_S/IQ3_XXS, uncensored, MTP integrado |
| Mistral-5-Nano-Preview (NemoChonk-Nano-95B-A7B-Preview) | 95B / 7B MoE | 1.048.576 (segun pack) | Probable | No disponible | Hugging Face (original Mistral) | Modelo base sin ablacion de rechazo; requiere cuantizacion manual |
| botBehavior/NemoChonk-Nano-95B-A7B-Heterosis | 95B / 7B MoE | 1.048.576 | Si (Pixtral) | No disponible | Safetensors en HF | version sin cuantizar y con rechazo ablacionado; ~190 GB en BF16/FP8 |
| Alternativas MoE de codigo abierto de ~100B activas ~7B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo ingles: los metadatos listan exclusivamente `en`, por lo que el rendimiento en castellano no esta garantizado y previsiblemente sera inferior.
- Contenido ablacionado (uncensored): al eliminar las barreras de rechazo, el modelo puede generar contenido sensible, ofensivo o inapropiado dentro de marcos legales; requiere moderacion en produccion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar hechos, referencias o codigo incorrecto; en contexto tan largo (1M) la degradacion puede no ser evidente.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base Mistral-5-Nano-Preview antes de utilizarlo en productos.
- Cuantizacion Q3: aunque el autor afirma preservar calidad, una cuantizacion Q3_K_XL por debajo de 8 bits introduce degradacion numera, especialmente en tareas matematicas o de razonamiento fino; los benchmarks publicados no existen para verificar esta afirmacion.
- Dependencia del runtime Basalt: el archivo `.basalt` no es un formato estandar como GGUF; requiere Basalt o Basalt-Ada, lo que limita la portabilidad a otros motores de inferencia.
- Memoria: cargar 49,7 GiB exige al menos 64 GB de VRAM/RAM combinadas y puede provocar una utilizacion intensa del disco o PCIe en configuraciones pequenas; latencia degradada si los expertos se traen constantemente desde almacenamiento.
- Los detalles de entrenamiento (tokens, datos, RLHF/DPO) no estan documentados en la ficha, lo que dificulta evaluar sesgos y procedencia de datos.
- El pipeline declarado es image-text-to-text, pero no se han publicado pruebas de calidad de la vision mas alla del test de un circulo azul ('Blue'), por lo que su robustez multimodal es desconocida.

## Enlaces

- Hugging Face (pack principal): https://huggingface.co/DarkKitsune/NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored
- Modelo base Heterosis: https://huggingface.co/botBehavior/NemoChonk-Nano-95B-A7B-Heterosis
- Modelo original Mistral-5-Nano-Preview: no se proporciona enlace directo en la informacion disponible (referencia a `mistralai/NemoChonk-Nano-95B-A7B-Preview`).
