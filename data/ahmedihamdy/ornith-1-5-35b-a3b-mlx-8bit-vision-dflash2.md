# ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision-DFLASH2

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit-vision-DFLASH2 es una distribucion cuantizada a 8 bits del modelo multimodal Ornith 1.5 35B A3B, empaquetada junto con un modelo borrador de decodificacion especulativa (DFlash2) en un unico repositorio. Lo publica el usuario ahmedihamdy y esta pensado para ejecutarse en Apple Silicon mediante la aplicacion Astronomical, una app de escritorio de codigo abierto para inferencia local de modelos abiertos. El modelo resuelve el problema de ejecutar un MoE multimodal de 35B parametros en un Mac con memoria unificada, combinando cuantizacion 8-bit, vision tower en bf16 y decodificacion especulativa con arbol de borradores.

La arquitectura es un transformer de mezcla de expertos (MoE) de tipo qwen3_5_moe: 35.107.180.016 parametros totales, de los cuales se activan 8 de 256 expertos por token (aproximadamente 3B parametros activos), lo que reduce el coste de computo por token frente a un modelo denso del mismo tamano. El contexto declarado alcanza los 262.144 tokens y el modelo acepta entrada image-text-to-text, es decir, texto e imagenes combinados.

Su relevancia actual radica en que empaqueta en una sola descarga (unos 36-38,8 GB) tanto los pesos 8-bit del modelo principal como el drafter DFlash2, de modo que la decodificacion especulativa funciona sin configuracion adicional. La vision tower se conserva a precision completa (27 bloques, 447M parametros en bf16), lo que evita la degradacion tipica de cuantizar el encoder visual. Esta orientado a un publico de desarrolladores que quieren privacidad local y razonamiento multimodal sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), multimodal con vision tower |
| Parametros totales | 35.107.180.016 |
| Parametros activos | ~3B (8 de 256 expertos por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8-bit (pesos de texto y expertos); vision tower en bf16 |
| Idiomas soportados | en |
| Licencia | other (mit-and-apache-2.0, ver NOTICE) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 256 expertos enrutados, de los que se activan 8 por token, lo que da lugar a unos 3B parametros activos sobre un total de 35B. Incorpora una vision tower completa de 27 bloques y 447M parametros mantenida en bf16, entrenada junto con los pesos de texto originales; el autor indica que se verifico la compatibilidad entre torre y pesos de texto (24 de 24 tensores de texto muestreados coinciden con la base). El modelo base es Ornith-1.5-35B-A3B-MLX-8bit-vision, y el drafter procede de jzinno/Ornith-1.5-35B-A3B-DFlash2.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable de este build es la integracion de decodificacion especulativa con arbol de borradores: el drafter propone 3 tokens por ronda, ramificando en alternativas cuando no tiene confianza, y el modelo principal verifica las 4 filas en un solo paso, aceptando cada token coincidente mas uno propio, con hasta 4 tokens por ronda. El autor senala que el drafting solo se activa con el modelo completo y el drafter en memoria, y que las kernels de drafting aprovechan las unidades matriciales de la GPU de la familia M5.

## Capacidades

- Generacion de texto y razonamiento previo a la respuesta (modo de razonamiento declarado en la model card).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Llamada a herramientas (tool calling / function calling).
- Razonamiento multi-paso orientado a agentes.
- Generacion de codigo, con integracion declarada en agentes tipo Claude, Codex y OpenCode mediante la app Astronomical.
- Decodificacion especulativa integrada con arbol de borradores DFlash2 para acelerar la generacion.
- Soporte multilingue limitado al ingles segun el campo language.
- Contexto de hasta 262.144 tokens para conversaciones y documentos largos.

## Casos de uso

- Asistente local con privacidad: al ejecutarse en el Mac del usuario mediante Astronomical, ninguna consulta sale del equipo; adecuado para documentos sensibles o entornos sin conexion.
- Analisis de imagenes y documentos combinados: el modelo acepta texto e imagenes en la misma peticion, util para extraer informacion de capturas, diagramas o fotografias junto a instrucciones textuales.
- Agente de codigo en local: la app permite lanzar agentes tipo Claude, Codex u OpenCode apuntando a este modelo, lo que facilita tareas de refactorizacion o generacion de codigo sin enviar el repositorio a un servicio externo.
- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno largas y arrastrar historial extenso sin truncar.
- Procesamiento de documentos extensos: resumen y consulta sobre contratos, informes o manuales que superan la ventana de modelos densos mas pequenos.
- Prototipado de pipelines multimodales: cualquier herramienta que hable la API de OpenAI o Anthropic puede conectarse al servidor local de Astronomical, lo que simplifica integrar el modelo en prototipos existentes.
- Evaluacion de tecnicas de decodificacion especulativa: al incluir el drafter DFlash2 y un manifiesto con SHA-256 de cada fichero, sirve como referencia reproducible para medir aceleraciones de drafting en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: aproximadamente 36 GB (el repositorio ocupa 38,8 GB).
- Memoria para velocidad completa: unos 37 GB de memoria de modelo, lo que en la practica requiere un Mac con 64 GB o mas de memoria unificada.
- Aceleracion del drafting: kernels optimizados para la GPU de la familia M5; en Macs sin GPU M5 el modelo funciona pero decodifica un token a la vez, como el build 8-bit sin drafter.
- Memoria insuficiente: Astronomical mantiene parte de los expertos en el SSD y los lee bajo demanda, lo que permite ejecutar el modelo en equipos con mucha menos memoria a costa de velocidad.
- Despliegue: aplicacion Astronomical (macOS 14 o posterior, Apple Silicon), con CLI `astronomical` y servidor local compatible con las APIs de OpenAI y Anthropic.
- Latencia y throughput: no disponibles; la model card solo indica que el drafting aporta hasta 4 tokens por ronda a partir de 2.048 tokens de conversacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-8bit-vision-DFLASH2 | 35B totales, ~3B activos | 262.144 | Texto + imagen | mit-and-apache-2.0 | MLX, via Astronomical |
| Ornith-1.5-35B-A3B-MLX-8bit-vision | 35B totales, ~3B activos | 262.144 | Texto + imagen | no disponible en la informacion | MLX |
| Ornith-1.5-35B-A3B-OptiQ-DFLASH2-4bit | 35B totales, ~3B activos | 262.144 | Texto + imagen | no disponible en la informacion | MLX, unos 13 GB mas ligero |
| Ornith-1.5-35B-A3B-DFlash2 | 35B totales, ~3B activos | no disponible | Texto | no disponible en la informacion | MLX (drafter) |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de error; como en cualquier modelo generativo, conviene verificar salidas en produccion.
- Sesgos: no se proporciona informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Licencia: la licencia es "other" con nombre mit-and-apache-2.0 y un fichero NOTICE que debe consultarse; la combinacion de licencias exige revisar las condiciones antes de uso comercial.
- Plataforma: orientado exclusivamente a Apple Silicon y a la libreria MLX; no es directamente desplegable en CUDA, vLLM o TGI.
- Memoria: el drafting solo funciona con el modelo completo y el drafter en memoria (unos 37 GB); por debajo de ese umbral se pierde la aceleracion o se recurre a offload a SSD.
- Precision: los pesos de texto estan cuantizados a 8 bits; aunque la vision tower se mantiene en bf16, puede haber perdida de calidad frente a los pesos originales en tareas de razonamiento exigente.
- Madurez: el repositorio tiene muy pocas descargas (89) y cero likes, y depende de una aplicacion concreta (Astronomical) para su uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision-DFLASH2
- Modelo base: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision
- Modelo borrador DFlash2: https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- Build OptiQ 4-bit DFLASH2: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-OptiQ-DFLASH2-4bit
- Fichero NOTICE de licencia: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision-DFLASH2/blob/main/NOTICE
- Aplicacion Astronomical: https://getastronomical.com/
- Descargas de Astronomical: https://github.com/aosama/astronomical/releases/latest
- API local de Astronomical: https://getastronomical.com/local-api.html
