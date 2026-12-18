# heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF

## Resumen

`invoice-receipt-bank-statement-0.5b-GGUF` es un ajuste fino (fine-tune) de Qwen2.5-0.5B-Instruct, publicado por el usuario `heartandkarma`, orientado a la extraccion de datos estructurados en JSON a partir de documentos financieros: facturas, recibos y extractos bancarios. El modelo se distribuye exclusivamente en formato GGUF y esta pensado para ejecutarse en CPU o en hardware de muy baja capacidad (edge), lo que lo convierte en una alternativa ligera para pipelines de extraccion documental sin dependencia de GPU.

El modelo base aporta una arquitectura transformer decoder-only de aproximadamente 494 millones de parametros, con soporte conversacional y una ventana de contexto heredada de la familia Qwen2.5. El ajuste se realizo sobre el dataset `heartandkarma/amber-fin-extract-2k`, de generacion sintetica segun la propia model card, y esta etiquetado como "clean-room". La licencia es Apache-2.0, aunque el repositorio aplica un gating manual de acceso que, segun el autor, no anade restricciones comerciales.

Es relevante ahora porque los modelos de menos de 1.000 millones de parametros cuantizados en GGUF permiten desplegar extraccion estructurada en entornos locales o sin GPU, y porque el autor publica ademas un ecosistema de evaluacion (arenas de comparacion, kits de auditoria y bundles de datos etiquetados) que contextualiza el uso del modelo. Conviene senalar que el propio autor advierte de que no se ha publicado ninguna cifra de precision para este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (el repositorio incluye variantes cuantizadas; el detalle de cada tipo no esta especificado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de ajuste | heartandkarma/amber-fin-extract-2k |
| Tamano del repositorio | 1,9 GB |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parametros con atencion causal estandar y capacidad conversacional. Sobre esa base se aplico un ajuste fino supervisado orientado a la tarea de extraccion de campos desde documentos financieros y a la generacion de salida JSON estructurada.

Segun la model card, los datos de entrenamiento proceden del dataset `heartandkarma/amber-fin-extract-2k`, cuyos objetivos son de generacion sintetica. El autor indica explicitamente que, al ser sinteticos, cualquier metrica de precision reflejaria el techo del generador y no la precision en documentos reales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y salida estructurada en JSON para extraccion de campos de facturas, recibos y extractos bancarios.
- Extraccion de entidades y valores numericos orientada a documentos financieros (importes, fechas, lineas de detalle).
- Soporte conversacional heredado del modelo base (etiqueta `conversational`).
- Capacidad de ejecucion en CPU y en dispositivos de baja capacidad (etiquetas `cpu`, `edge`, `tiny`).
- Compatible con endpoints y con el ecosistema GGUF (`llama.cpp`, `ollama`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Extraccion de campos de facturas en local: el modelo recibe el texto de una factura y devuelve un JSON con importes, fechas y conceptos; su tamano reducido permite ejecutarlo en CPU dentro de un flujo de contabilidad sin enviar documentos a la nube.
- Procesamiento de recibos en dispositivos edge: al caber en hardware de baja capacidad, puede integrarse en terminales o equipos de punto de venta para estructurar recibos en tiempo real.
- Normalizacion de extractos bancarios: convierte lineas de movimiento de un extracto en registros JSON para su posterior conciliacion con sistemas contables.
- Preprocesado en pipelines de documentos: actua como primera etapa que transforma texto no estructurado en JSON antes de pasarlo a un modelo mayor o a una base de datos.
- Prototipado y pruebas de integracion: su licencia Apache-2.0 y su formato GGUF facilitan validar rapidamente un flujo de extraccion documental antes de invertir en modelos mayores.
- Clasificacion y verificacion de documentos financieros: puede usarse para comprobar campos esperados en facturas y recibos dentro de un proceso de auditoria automatizada, siempre que se valide con documentos propios.
- Ejecucion offline en entornos con requisitos de privacidad: al no requerir GPU ni servicios externos, encaja en escenarios donde los documentos no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint concreto. El autor advierte explicitamente de que no existe una cifra de precision publicada para este modelo y de que sus objetivos de entrenamiento son sinteticos. Las metricas que aparecen en la model card (por ejemplo, 90,0 % de veredicto exacto frente a 42,7 % sin ajuste, macro-F1 de 88,7 y 13/13 dominios) corresponden al modelo `amber-enterprise-auditor-3b-GGUF`, no a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 494 millones de parametros en GGUF, las variantes cuantizadas de 4 bits ocupan del orden de 300-400 MB de pesos; el repositorio completo ocupa 1,9 GB por incluir varias cuantizaciones.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta consumer moderna (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente, asi como A100 o H100 en entornos de servidor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, e incluso en CPU.
- Opciones de despliegue: `llama.cpp`, `ollama` (etiqueta `ollama`), y servidores compatibles con GGUF; el repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| invoice-receipt-bank-statement-0.5b-GGUF (este) | 494 M | No disponible | GGUF | Apache-2.0 | Ajuste especifico para extraccion financiera; gating manual de acceso |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | No disponible | Safetensors / GGUF | Apache-2.0 | Modelo generalista conversacional; sin ajuste documental |
| amber-enterprise-auditor-3b-GGUF | ~3 B | 4.096 (evaluado) | GGUF | Apache-2.0 | Modelo del mismo autor, 13 dominios, con metricas publicadas |

## Limitaciones y advertencias

- No hay cifras de precision publicadas para este checkpoint; el autor recomienda re-evaluarlo con documentos propios desidentificados antes de confiar en el.
- Los datos de entrenamiento son sinteticos, por lo que el rendimiento en documentos reales puede diferir del observado en el conjunto de ajuste.
- Solo soporta ingles; no hay garantia de comportamiento en otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion para documentos extensos.
- El repositorio aplica un gating manual de acceso; aunque el autor indica que se aprueba a todos y que no anade restricciones comerciales, introduce una dependencia operativa para la descarga.
- La model card incluye promociones de kits y bundles de pago en USDC; conviene separar el modelo (Apache-2.0, gratuito) del material comercial asociado.
- Riesgo de alucinacion en campos extraidos: al ser un modelo pequeno, la salida JSON debe validarse y verificarse aritmeticamente en el pipeline.
- No es una herramienta de redaccion ni de anonimizacion; el autor lo describe como orientado a extraccion/veredicto, no a redaccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Demo en vivo: https://huggingface.co/spaces/heartandkarma/amber-finance-auditor-live
- Arena de comparacion: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Modelo insignia 3B: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Servidor MCP: https://amberprotocol.org/mcp
- Tienda de bundles: https://amberprotocol.org/store
