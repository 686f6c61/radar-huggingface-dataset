# G1mmer/Unlimited-SVG

## Resumen

Unlimited SVG Works es un modelo multimodal vision-lenguaje desarrollado por Baidu que convierte imagenes en graficos vectoriales SVG estructurados y editables. Se construye sobre la arquitectura DeepSeek-OCR y se distribuye bajo licencia MIT, con un total de 3.336.106.240 parametros y un regimen de computo disperso mediante mezcla de expertos (MoE) que activa aproximadamente 0,5B de parametros por token.

El modelo aborda un cuello de botella concreto: generar un SVG completo para una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo donde los modelos densos se vuelven lentos y costosos. Unlimited SVG ataca el problema desde dos frentes: en la entrada, DeepEncoder comprime una imagen de 2048 x 2048 en tan solo 1024 tokens visuales preservando detalles finos como texto pequeno, trazos delgados y coordenadas espaciales exactas; en la decodificacion, la arquitectura MoE mantiene la generacion en tiempo real mas alla de los 10.000 tokens.

Su relevancia actual radica en que hace practica la conversion imagen-a-SVG de alta fidelidad en un modelo compacto y desplegable localmente, en lugar de depender de APIs de frontera. El modelo soporta inferencia global a 2048 x 2048 y se integra con Transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-OCR (vision-lenguaje con mezcla de expertos, DeepEncoder) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | ~0,5B por token (MoE) |
| Longitud de contexto | No disponible de forma explicita; soporta generaciones de mas de 10.000 tokens |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Unlimited SVG se basa en DeepSeek-OCR, un modelo vision-lenguaje con arquitectura de mezcla de expertos. El componente DeepEncoder comprime una imagen completa de 2048 x 2048 en 1024 tokens visuales, reduciendo drasticamente el prefijo visual antes de que empiece la decodificacion y conservando al mismo tiempo detalles finos como texto pequeno, trazos delgados y coordenadas espaciales exactas. La decodificacion emplea una arquitectura MoE que activa aproximadamente 0,5B de parametros por token, lo que permite sostener generacion en tiempo real mas alla de los 10.000 tokens con un coste de computo disperso.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de un prefijo visual minimo (1024 tokens para una imagen de 2048 x 2048) con computo activo escaso, disenada especificamente para el regimen de contexto largo que exige la generacion de SVG complejos.

## Capacidades

- Conversion de imagenes a SVG: redibuja cualquier imagen como un grafico vectorial estructurado y editable.
- Comprension de imagenes de alta resolucion: inferencia global a 2048 x 2048 sin tiling.
- Preservacion de detalles finos: texto pequeno, trazos delgados y coordenadas espaciales exactas.
- Generacion de contexto largo: sostiene salidas de mas de 10.000 tokens en tiempo real.
- Generacion determinista o con muestreo: modo greedy por defecto y temperatura ajustable segun el tipo de imagen.
- Manejo de transparencia: compone pixeles alfa sobre blanco para evitar fondos negros.
- Soporte de pipeline image-text-to-text en Transformers.
- Compatibilidad con vLLM para despliegue de alto rendimiento.

## Casos de uso

- Vectorizacion de planos CAD y diagramas tecnicos: con temperatura baja (0-0,3) el modelo preserva geometria precisa y texto, lo que lo hace adecuado para convertir esquemas de ingenieria en SVG editables.
- Conversion de graficos y charts a formato vectorial: mantiene la consistencia exacta de detalles y etiquetas, util para documentacion tecnica y publicaciones.
- Digitalizacion de logotipos e iconografia: transforma imagenes raster en SVG editables para equipos de diseno, aprovechando la preservacion de trazos delgados.
- Recreacion de escenas naturales y fotografias como ilustracion vectorial: con temperatura mas alta (0,5-0,8) se evitan bucles repetitivos y se generan trazos mas variados.
- Procesamiento por lotes en pipelines de diseno: al ser un modelo compacto desplegable localmente, puede integrarse en flujos automatizados de conversion masiva de activos graficos.
- Extraccion de estructura visual de documentos: la compresion de imagenes de 2048 x 2048 en 1024 tokens permite procesar documentos densos en texto con un coste de contexto reducido.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio con licencia MIT, es apto para organizaciones que no pueden enviar imagenes a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 3.336.106.240 parametros en BF16 el peso completo ronda los 6,7 GB, por lo que se requiere una GPU con al menos ~8-10 GB de VRAM para inferencia en BF16.
- GPU recomendadas: se indica una GPU compatible con BF16 y NVIDIA driver compatible; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 12 GB o mas de VRAM en BF16, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: Transformers (documentado con `trust_remote_code=True`) y vLLM (documentado con `temperature=0`).
- Entorno: x86-64 Linux con `uv`, driver NVIDIA compatible y GPU libre con soporte BF16.
- Latencia y throughput: no disponibles; la model card afirma generacion en tiempo real mas alla de los 10.000 tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la fidelidad geometrica puede degradarse en imagenes muy complejas.
- En escenas naturales y fotografias, con temperatura baja puede caer en bucles repetitivos; se recomienda subir la temperatura a 0,5-0,8.
- En CAD, diagramas y charts conviene mantener temperatura baja (0-0,3) para no perder precision geometrica y de texto.
- Idiomas soportados no documentados.
- Longitud de contexto maxima no declarada de forma explicita.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias de codigo personalizado (`trust_remote_code=True`) antes de desplegar en produccion.
- El modelo requiere ejecutar codigo remoto del repositorio, lo que implica un riesgo de seguridad a evaluar en entornos controlados.
- La fecha de creacion del repositorio (2026-12-06) y el contenido de la model card deben verificarse contra la fuente oficial antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/G1mmer/Unlimited-SVG
- Hugging Face oficial (Baidu): https://huggingface.co/baidu/Unlimited-SVG
- GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
