# dwsolutions/UnlimitedSVG

## Resumen

Unlimited SVG Works es un modelo multimodal desarrollado por Baidu que convierte cualquier imagen en un archivo SVG estructurado y editable. El modelo aborda un cuello de botella concreto: generar el SVG completo de una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo en el que los modelos grandes se vuelven lentos y caros. Unlimited SVG ataca el problema por ambos extremos, comprimiendo la entrada visual y reduciendo el coste de decodificacion.

El modelo se construye sobre DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) que activa solo unos 0,5B de parametros por token. Su codificador visual, DeepEncoder, comprime una imagen de 2048 x 2048 en tan solo 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales exactas. El resultado es un prefijo visual minimo combinado con un computo activo disperso, lo que permite mantener generacion en tiempo real mas alla de los 10.000 tokens en un modelo compacto y desplegable localmente.

La relevancia actual del modelo reside en su eficiencia: ofrece conversion imagen-a-SVG de largo horizonte sin depender de APIs fronterizas pesadas. El repositorio en Hugging Face es una copia (dwsolutions/UnlimitedSVG) del modelo original de Baidu, con licencia MIT y pesos en safetensors que suman 3.336.106.240 parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), basado en DeepSeek-OCR (deepseek_vl_v2) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | Aproximadamente 0,5B por token |
| Longitud de contexto | No disponible (el modelo sostiene generacion mas alla de 10.000 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Unlimited SVG se apoya en DeepSeek-OCR como base y emplea una arquitectura de mezcla de expertos en la que solo se activan aproximadamente 0,5B de parametros por token, frente a los 3,34B totales. El componente clave en la entrada es DeepEncoder, un codificador visual que comprime una imagen completa de 2048 x 2048 en 1024 tokens de vision, manteniendo detalles finos como texto pequeno, trazos delgados y coordenadas espaciales exactas. Esto reduce drasticamente el prefijo visual antes de que empiece la decodificacion.

En la salida, la combinacion de un prefijo visual minimo con un computo activo disperso permite sostener la generacion de SVG en tiempo real mas alla de los 10.000 tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Conversion de imagenes a SVG: redibuja cualquier imagen como un SVG estructurado y editable.
- Vision de alta resolucion: procesa imagenes de hasta 2048 x 2048 con preservacion de detalles finos.
- Generacion de contexto largo: mantiene la generacion mas alla de 10.000 tokens de salida.
- Manejo de imagenes con transparencia: compone los pixeles alfa sobre blanco para evitar artefactos negros.
- Control de temperatura por tipo de imagen: temperaturas bajas (0-0,3) para CAD, diagramas y graficos; temperaturas mas altas (0,5-0,8) para escenas naturales y fotos.
- Generacion determinista: modo greedy por defecto (do_sample=False en Transformers, temperature=0 en vLLM).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Vectorizacion de planos y diagramas CAD: con temperatura baja (0-0,3) el modelo preserva geometria exacta y texto, lo que permite convertir planos tecnicos en SVG editables para su posterior edicion en herramientas vectoriales.
- Digitalizacion de graficos y charts: la compresion de 2048 x 2048 a 1024 tokens de vision conserva etiquetas y ejes, de modo que el SVG resultante mantiene los datos legibles y editables.
- Conversion de logotipos e iconos: el manejo de transparencia (composicion alfa sobre blanco) y la preservacion de trazos finos lo hacen adecuado para vectorizar marcas e iconografia.
- Redibujado de ilustraciones y escenas naturales: con temperaturas de 0,5-0,8 se evitan bucles repetitivos y se generan trazos mas variados, util para convertir fotos o ilustraciones en arte vectorial.
- Generacion local sin dependencia de APIs: al activar solo ~0,5B parametros por token, el modelo puede desplegarse en una GPU local con BF16, lo que permite procesar lotes de imagenes sin coste por llamada de API.
- Pipelines de documentacion tecnica: la capacidad de contexto largo (mas alla de 10.000 tokens) permite convertir diagramas complejos de manuales en SVG editables dentro de flujos automatizados de publicacion.
- Prototipado en entornos con recursos limitados: su naturaleza compacta y su licencia MIT facilitan la integracion en herramientas internas y la experimentacion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,34B parametros totales en BF16, los pesos ocupan aproximadamente 6,7 GB; se recomienda una GPU con al menos 8-12 GB de VRAM para margen de activaciones y contexto largo.
- GPU recomendadas: cualquier GPU NVIDIA compatible con BF16; el modelo esta pensado para despliegue local en hardware compacto.
- Cabe en GPU de consumo: si, en tarjetas con suficiente VRAM (por ejemplo, gama RTX con 12 GB o mas), dado el reducido numero de parametros activos.
- Opciones de despliegue: Transformers (torch 2.6.0, transformers 4.46.3) y vLLM (soporta peticiones con temperatura configurable).
- Latencia y throughput: la model card afirma generacion en tiempo real mas alla de 10.000 tokens, pero no se ofrecen cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el propio modelo se posiciona frente a APIs fronterizas como GPT-6.2 Astra y Claude Fable 5.2 en terminos de eficiencia para generacion SVG de largo horizonte, pero sin cifras publicadas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la generacion de SVG puede introducir trazos o elementos inexistentes en la imagen original.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada y los idiomas soportados no estan disponibles.
- La temperatura debe ajustarse manualmente segun el tipo de imagen; un valor inadecuado puede producir bucles repetitivos (escenas naturales) o perdida de precision geometrica (diagramas).
- Las imagenes con transparencia deben componerse sobre blanco antes de la inferencia para evitar artefactos negros.
- El repositorio es una copia de terceros (dwsolutions) del modelo original de Baidu; conviene verificar la integridad y procedencia de los pesos.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright correspondiente.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en flujos agenticos complejos.

## Enlaces

- Modelo en Hugging Face (copia): https://huggingface.co/dwsolutions/UnlimitedSVG
- Modelo original en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
