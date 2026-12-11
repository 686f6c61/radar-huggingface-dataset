# naeemkhan9293/Unlimited-SVG

## Resumen

Unlimited-SVG Works es un modelo multimodal desarrollado por Baidu que convierte imágenes en gráficos vectoriales SVG estructurados y editables. El modelo aborda un cuello de botella concreto: generar un SVG completo de una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo donde los modelos grandes se vuelven lentos y costosos. Unlimited-SVG ataca el problema desde dos frentes: compresion de entrada y computo disperso en decodificacion.

En la entrada, el DeepEncoder comprime una imagen completa de 2048 x 2048 pixeles en solo 1024 tokens de vision, preservando detalles finos como texto pequeno, trazos delgados y coordenadas espaciales exactas. En la decodificacion, su arquitectura de mezcla de expertos (MoE) activa solo aproximadamente 0,5B parametros por token, lo que permite mantener generacion en tiempo real mas alla de los 10.000 tokens en un modelo compacto y desplegable localmente.

El modelo se construye sobre DeepSeek-OCR, cuenta con 3.336.106.240 parametros totales y se distribuye bajo licencia MIT. Es relevante para equipos que necesitan vectorizacion automatizada de diagramas, planos CAD, graficos y fotografias sin depender de APIs de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE basado en DeepSeek-OCR (tag deepseek_vl_v2) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | aproximadamente 0,5B por token (MoE) |
| Longitud de contexto | no disponible (soporta generaciones de mas de 10.000 tokens) |
| Tipos de cuantizacion | no disponible (inferencia documentada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Unlimited-SVG emplea una arquitectura de mezcla de expertos construida sobre DeepSeek-OCR. El componente de vision, DeepEncoder, comprime una imagen de 2048 x 2048 pixeles en 1024 tokens visuales, reduciendo drasticamente el prefijo visual antes de que empiece la decodificacion y conservando simultaneamente texto fino, trazos delgados y coordenadas espaciales precisas. El decodificador MoE activa solo unos 0,5B parametros por token, lo que combina un prefijo visual minimo con un computo activo disperso.

El modelo esta disenado especificamente para el regimen de contexto largo que exige la generacion de SVG, donde las salidas superan habitualmente los 10.000 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La inferencia documentada se realiza en BF16 con atencion eager y soporta inferencia global a 2048 x 2048 sin mosaico.

## Capacidades

- Conversion de imagenes a SVG estructurado y editable, incluyendo diagramas, planos CAD, graficos y fotografias.
- Comprension de imagen y texto (pipeline image-text-to-text) con extraccion de texto fino y geometria precisa.
- Generacion de secuencias largas de mas de 10.000 tokens manteniendo velocidad en tiempo real.
- Procesamiento de imagenes de hasta 2048 x 2048 pixeles en una sola pasada, con gestion de transparencias (composicion sobre blanco).
- Control de determinismo mediante temperatura: valores bajos (0-0,3) para CAD, diagramas y graficos; valores altos (0,5-0,8) para escenas naturales y fotos.
- Soporte de inferencia con Transformers y vLLM.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Vectorizacion de planos CAD y diagramas tecnicos: con temperatura baja (0-0,3) el modelo preserva geometria exacta y texto, produciendo SVG editables a partir de capturas o escaneos de planos.
- Conversion de graficos y charts a SVG: util para reconstruir visualizaciones de datos en formato vectorial editable, manteniendo etiquetas y ejes con precision.
- Digitalizacion de logotipos e iconos: el manejo de transparencias y trazos delgados permite generar SVG limpios a partir de imagenes con fondo transparente.
- Ilustracion vectorial de escenas naturales: con temperatura mas alta (0,5-0,8) se generan trazos variados para fotos y escenas, evitando bucles repetitivos.
- Automatizacion de pipelines de diseno: integracion en flujos que convierten activos raster en vectores para edicion posterior en herramientas de diseno.
- Procesamiento local en hardware compacto: al activar solo unos 0,5B parametros por token, es viable desplegarlo en GPUs locales en lugar de depender de APIs de frontera.
- Extraccion de texto y estructura de documentos visuales: el DeepEncoder conserva texto pequeno, lo que permite reconstruir diagramas con etiquetas legibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,7 GB y la inferencia documentada usa BF16, por lo que se requiere una GPU compatible con BF16 con memoria suficiente para los pesos completos (3,34B parametros totales).
- GPU recomendadas: se indica una GPU NVIDIA compatible con BF16; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: Transformers (version 4.46.3 documentada) y vLLM.
- Latencia y throughput: se afirma generacion en tiempo real mas alla de 10.000 tokens gracias a los aproximadamente 0,5B parametros activos por token, pero no se aportan cifras concretas de latencia ni throughput.
- Entorno: x86-64 Linux con `uv`, driver NVIDIA compatible y GPU con BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Unlimited-SVG | 3,34B totales / ~0,5B activos | no disponible (salidas >10.000 tokens) | MIT | Hugging Face, ModelScope, demo en Spaces |
| DeepSeek-OCR (base arquitectonica) | no disponible | no disponible | no disponible | no disponible |
| GPT-6.2 Astra | no disponible | no disponible | propietaria | API |
| Claude Fable 5.2 | no disponible | no disponible | propietaria | API |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo.
- Riesgo de alucinacion: no cuantificado; en tareas de reconstruccion geometrica puede introducir imprecisiones en coordenadas o texto.
- La temperatura debe ajustarse por tipo de imagen: valores altos en CAD o diagramas degradan la fidelidad; valores bajos en fotos pueden provocar bucles repetitivos.
- Las imagenes con canal alfa deben componerse sobre blanco antes de la inferencia para evitar que los pixeles transparentes se vuelvan negros.
- No se especifican los idiomas soportados, lo que limita la evaluacion de su cobertura multilingue.
- No se documenta soporte de tool calling ni de flujos de agentes, lo que restringe su uso en pipelines automatizados complejos.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- El modelo es reciente (publicado el 2026-12-01) y cuenta con 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/naeemkhan9293/Unlimited-SVG
- Hugging Face oficial (Baidu): https://huggingface.co/baidu/Unlimited-SVG
- GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
