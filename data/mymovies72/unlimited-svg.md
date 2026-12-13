# Mymovies72/Unlimited-SVG

## Resumen

Unlimited SVG Works (publicado en Hugging Face como `Mymovies72/Unlimited-SVG`, espejo del modelo oficial `baidu/Unlimited-SVG`) es un modelo multimodal de Baidu que convierte imagenes en graficos vectoriales SVG estructurados y editables. El modelo aborda un cuello de botella concreto: generar el SVG completo de una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo donde los modelos densos grandes se vuelven lentos y caros. Unlimited SVG ataca el problema por ambos extremos: comprime la imagen de entrada y reduce el coste de decodificacion.

En la entrada, el codificador DeepEncoder condensa una imagen de 2048 × 2048 en solo 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales exactas. En la salida, una arquitectura de mezcla de expertos (MoE) activa aproximadamente 0,5B parametros por token, lo que permite mantener generacion en tiempo real mas alla de los 10.000 tokens. El resultado es un modelo compacto y desplegable localmente, sin depender de APIs frontier.

El modelo se construye sobre DeepSeek-OCR (arquitectura `deepseek_vl_v2`) y se distribuye con licencia MIT, lo que facilita su uso comercial. Su relevancia actual radica en habilitar pipelines de vectorizacion de imagenes a SVG de forma local y economica, un caso de uso con demanda creciente en diseno, CAD y documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en DeepSeek-OCR (`deepseek_vl_v2`), con codificador DeepEncoder y decodificador MoE |
| Parametros totales | 3.336.106.240 (aprox. 3,34B) |
| Parametros activos | Aproximadamente 0,5B por token (MoE) |
| Longitud de contexto | No disponible (el modelo sostiene generacion mas alla de 10.000 tokens segun la model card) |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Unlimited SVG es un modelo vision-language construido sobre DeepSeek-OCR. La parte visual la aporta DeepEncoder, que comprime una imagen de 2048 × 2048 en 1024 tokens de vision conservando detalles finos como texto pequeno, trazos finos y coordenadas espaciales. La parte de lenguaje emplea una arquitectura de mezcla de expertos que activa aproximadamente 0,5B parametros por token, lo que reduce el coste computacional de la decodificacion en regimenes de contexto muy largo.

La innovacion principal es la combinacion de un prefijo visual minimo con computo activo disperso, lo que permite sostener generacion de mas de 10.000 tokens de forma practica. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Conversion de imagenes a SVG estructurado y editable.
- Procesamiento de imagenes de alta resolucion (2048 × 2048) mediante inferencia global, sin tiling.
- Preservacion de texto pequeno, trazos finos y coordenadas espaciales exactas en la salida vectorial.
- Generacion de secuencias largas (mas de 10.000 tokens) de forma sostenida.
- Control de temperatura para ajustar el comportamiento: valores bajos (0–0,3) para CAD, diagramas y graficos con geometria exacta; valores altos (0,5–0,8) para escenas naturales y fotos, evitando bucles repetitivos.
- Composicion de transparencias sobre blanco para evitar fondos negros en imagenes con canal alfa.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Vectorizacion de planos CAD y diagramas tecnicos: con temperatura baja (0–0,3) el modelo preserva geometria exacta y texto, generando SVG editables que se pueden integrar en flujos de ingenieria y documentacion tecnica.
- Conversion de graficos y charts a SVG: permite extraer ejes, etiquetas y formas de figuras cientificas o informes para reeditarlas en herramientas vectoriales, gracias a la preservacion de texto pequeno y coordenadas.
- Digitalizacion de logotipos e iconografia: a partir de imagenes raster se obtienen SVG escalables y editables, utiles en equipos de diseno que necesitan assets vectoriales sin redibujar manualmente.
- Redibujado de mapas y esquemas: la compresion de imagenes de 2048 × 2048 en 1024 tokens permite procesar planos y esquemas complejos manteniendo la estructura espacial.
- Generacion de ilustraciones vectoriales a partir de fotos: con temperatura alta (0,5–0,8) el modelo produce trazos mas variados para escenas naturales, adecuado para estilizacion artistica.
- Procesamiento local en produccion: al activar solo unos 0,5B parametros por token, el modelo puede desplegarse en infraestructura propia con una GPU compatible con BF16, evitando costes de APIs externas en pipelines de conversion masiva.
- Automatizacion de documentacion tecnica: integracion en pipelines que convierten capturas o diagramas en SVG insertables en manuales y wikis, con salida determinista en modo greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 6,7 GB y la inferencia documentada usa BF16, por lo que se requiere una GPU con capacidad suficiente para cargar los pesos en bfloat16 (orientativamente mas de 7 GB solo para pesos, mas overhead de activaciones y cache).
- GPU recomendadas: se indica una GPU compatible con BF16 y drivers NVIDIA en Linux x86-64; no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la model card solo exige una GPU BF16 libre.
- Opciones de despliegue: Transformers (version 4.46.3 documentada, con `trust_remote_code=True` y `attn_implementation="eager"`) y vLLM (soporta ajuste de temperatura en la peticion).
- Latencia y throughput: no se proporcionan cifras concretas; la model card afirma que sostiene generacion en tiempo real mas alla de 10.000 tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; se desconoce el comportamiento del modelo en dominios o estilos fuera de los datos de entrenamiento.
- Riesgo de alucinacion en la reconstruccion de elementos visuales: el modelo puede generar formas o texto que no corresponden exactamente a la imagen original, especialmente con temperatura alta.
- En imagenes con transparencias es necesario componer el canal alfa sobre blanco antes de la inferencia; de lo contrario, los pixeles transparentes pueden convertirse en negro.
- La longitud de contexto no esta especificada; aunque el modelo sostiene generaciones de mas de 10.000 tokens, no se documenta un limite duro.
- Idiomas soportados no disponibles; no se puede garantizar el tratamiento correcto de texto en idiomas distintos de los vistos en entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre los resultados.
- El repositorio consultado (`Mymovies72/Unlimited-SVG`) es un espejo no oficial con 0 descargas; para produccion conviene usar el repositorio oficial `baidu/Unlimited-SVG`.
- No se documentan tecnicas de alineacion (RLHF/DPO), por lo que el control de calidad de las salidas depende en gran medida de la temperatura y del tipo de imagen.

## Enlaces

- Repositorio consultado en Hugging Face: https://huggingface.co/Mymovies72/Unlimited-SVG
- Modelo oficial en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Codigo en GitHub: https://github.com/baidu/Unlimited-SVG
- Modelo en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
