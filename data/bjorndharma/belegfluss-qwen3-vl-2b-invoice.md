# bjorndharma/belegfluss-qwen3-vl-2b-invoice

## Resumen

belegfluss-qwen3-vl-2b-invoice es un ajuste fino mediante LoRA del modelo multimodal Qwen/Qwen3-VL-2B-Instruct, desarrollado por el usuario bjorndharma para el proyecto Belegfluss, una bandeja de entrada de facturas electronicas de codigo abierto. El modelo resuelve una tarea muy concreta: leer facturas en aleman e ingles (hasta tres imagenes de pagina mas la capa de texto del PDF) y devolver un unico objeto JSON con proveedor, numero de factura, fechas, totales, IVA y lineas de detalle. Su relevancia radica en que ofrece una alternativa autoalojada y de bajo coste frente a APIs comerciales de extraccion documental, con licencia Apache-2.0.

Tecnicamente es un transformer multimodal de 2.127.532.032 parametros (aproximadamente 2,13 mil millones) que combina un codificador visual con un modelo de lenguaje, y que se distribuye con los pesos LoRA fusionados en el modelo base en precision de 16 bits. El repositorio ocupa 4,3 GB e incluye tambien el adaptador LoRA por separado en el directorio `adapter/`. Fue entrenado con un conjunto pequeno y mayoritariamente sintetico (991 ejemplos de entrenamiento y 178 de validacion) sobre una unica GPU Kaggle T4.

El modelo esta pensado como un componente dentro de un pipeline con verificacion programatica: cada respuesta se valida con codigo (aritmetica de IVA, totales y campos obligatorios) y, si falla, se deriva a una persona. No debe usarse de forma autonoma para decisiones fiscales, legales o contables. Su interes actual es como ejemplo medido de comparacion entre un modelo pequeno autoalojado y una API de pago en una tarea documental acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen3-VL con adaptador LoRA fusionado en 16 bits |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens en el ejemplo de servicio con vLLM (`--max-model-len 16384`); limite nativo del base no disponible |
| Tipos de cuantizacion | no disponible (entrenado y servido en float16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | aleman (de) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct (revision `89644892e4d85e24eaac8bacfd4f463576704203`), un transformer multimodal que procesa imagenes de pagina junto con texto. Sobre el se aplico un ajuste LoRA con rango 16, alpha 32 y dropout 0,05 unicamente en las capas lineales del modelo de lenguaje, manteniendo congelado el codificador visual. La perdida se calcula solo sobre la respuesta (no sobre el prompt), durante 2 epocas con tasa de aprendizaje 2e-4 en float16 sobre una sola GPU Kaggle T4. El adaptador resultante se fusiono en el modelo base de 16 bits para su distribucion.

Los datos de entrenamiento son enteramente sinteticos o de dominio publico: facturas generadas por el generador de Belegfluss en cuatro maquetaciones con variantes de foto y escaneo, y facturas renderizadas de la suite de pruebas XRechnung de KoSIT (Apache-2.0) en cuatro apariencias, usando solo el split de desarrollo y nunca los ficheros de test. No se emplearon facturas reales ni datos personales. El conjunto consta de 991 ejemplos de entrenamiento y 178 de validacion, con la respuesta limitada a lo visible en las tres primeras paginas. El modelo fue entrenado exactamente con el prompt y el esquema JSON del sistema Belegfluss, por lo que otros prompts rinden peor.

## Capacidades

- Extraccion estructurada de facturas: devuelve un unico objeto JSON con proveedor, numero de factura, fechas, totales, IVA y lineas de detalle.
- Procesamiento multimodal: acepta hasta tres imagenes de pagina junto con la capa de texto del PDF.
- Salida estructurada compatible con JSON schema en el servidor OpenAI de vLLM.
- Capacidad conversacional heredada del modelo base Qwen3-VL-2B-Instruct.
- Soporte de aleman e ingles como idiomas de entrada y salida.
- Integrable en pipelines con validacion programatica posterior (aritmetica de IVA, totales y campos obligatorios).
- Capacidades generales del base (razonamiento, codigo, tool calling) no estan documentadas ni validadas en esta ficha; el ajuste esta especializado en extraccion de facturas.

## Casos de uso

- Bandeja de entrada de facturas electronicas: el modelo lee cada factura recibida, extrae los campos estructurados y los entrega al sistema Belegfluss para su registro, con verificacion automatica de totales e IVA antes de aceptar la respuesta.
- Contabilidad automatizada de pequenas empresas: procesa facturas de proveedores en aleman e ingles y genera asientos a partir del JSON extraido, derivando a revision humana los casos que fallan las comprobaciones.
- Conciliacion de facturas con pedidos: al devolver lineas de detalle y totales en un esquema fijo, permite comparar automaticamente lo facturado con lo pedido en el ERP.
- Digitalizacion de archivos en papel: las variantes de foto y escaneo del entrenamiento permiten procesar facturas fotografiadas o escaneadas de hasta tres paginas.
- Alternativa autoalojada a APIs de extraccion: sustituye llamadas a servicios de pago en entornos con requisitos de soberania del dato, al ejecutarse en infraestructura propia con licencia Apache-2.0.
- Evaluacion comparativa de modelos pequenos frente a APIs: sirve como referencia medida en el repositorio de Belegfluss para decidir cuando un modelo de 2B autoalojado es suficiente frente a una API comercial.
- Prototipado de pipelines documentales: su bajo requisito de hardware permite desplegar un entorno de pruebas completo en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `eval/reports/m7-comparison.md` del repositorio de Belegfluss, donde se comparan las puntuaciones con el modelo de API en dos conjuntos: el split de test (con maquetaciones presentes en entrenamiento, por lo que la cifra es optimista) y un conjunto con dos maquetaciones no vistas (la cifra honesta para proveedores nuevos). Esos resultados no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en float16 ocupa aproximadamente 4,3 GB de pesos; con cache KV y procesamiento de hasta tres imagenes se recomienda al menos 8-10 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para produccion con vLLM; RTX 4090 y RTX 3090 para despliegue en una sola GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en float16; el entrenamiento se realizo en una Kaggle T4 (16 GB).
- Opciones de despliegue: servidor compatible con OpenAI de vLLM con salidas estructuradas por JSON schema, segun el comando documentado (`--dtype half --max-model-len 16384 --limit-mm-per-prompt '{"image":3}'`); otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| belegfluss-qwen3-vl-2b-invoice | 2,13B | 16.384 tokens (configuracion vLLM) | Extraccion de facturas de/en a JSON | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2,13B | no disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| API comercial de extraccion documental (referencia en Belegfluss) | no disponible | no disponible | Extraccion de facturas | propietaria | API de pago |

La comparacion cuantitativa con el modelo de API esta en el informe `m7-comparison.md` del repositorio de Belegfluss, no incluido en la informacion disponible. No se conocen otros ajustes finos publicos de Qwen3-VL-2B especificos para facturas con los que comparar directamente.

## Limitaciones y advertencias

- Los datos de entrenamiento son pequenos y mayoritariamente sinteticos; el rendimiento con facturas reales de proveedores reales sera peor que en el conjunto de validacion.
- Solo soporta aleman e ingles, un maximo de tres paginas y no procesa escritura manuscrita.
- Entrenado con un prompt y un esquema JSON concretos del sistema Belegfluss; otros prompts producen resultados peores.
- No debe usarse para decisiones fiscales, legales o contables sin revision humana; es un modelo de investigacion y portfolio.
- Cada respuesta debe validarse con codigo (aritmetica de IVA, totales y campos obligatorios); el modelo no es fiable por si solo.
- Riesgo de alusionacion en campos no visibles en las tres primeras paginas o en maquetaciones no vistas.
- No se documentan sesgos especificos ni resultados de benchmarks en la informacion disponible.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales para uso comercial conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bjorndharma/belegfluss-qwen3-vl-2b-invoice
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio Belegfluss: https://github.com/LomadaDharmateja/belegfluss
- Informe de comparacion M7: `eval/reports/m7-comparison.md` dentro del repositorio de Belegfluss
- Suite de pruebas XRechnung de KoSIT: no disponible en la informacion proporcionada
