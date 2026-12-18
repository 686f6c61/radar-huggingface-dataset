# ad3digital2/MiniCPM5-2B-PTBR-Compras-GGUF

## Resumen

MiniCPM5-2B-PTBR-Compras (GGUF) es un ajuste fino mediante LoRA del modelo base openbmb/MiniCPM5-2B, publicado por el usuario ad3digital2. El modelo esta especializado en tareas de compras y gestion de proveedores para pequenas y medianas empresas en portugues de Brasil: extraccion de JSON estricto a partir de texto OCR de presupuestos y facturas, comparacion de ofertas, auditoria de pedidos frente a facturas y generacion de borradores de orden de compra con aprobacion humana obligatoria. Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de 1,56 GB, pensado para ejecutarse en local sin GPU.

La relevancia de esta ficha radica en que es un ejemplo de adaptacion vertical de un modelo pequeno (2B parametros) para un dominio concreto y con restricciones fuertes de privacidad y coste: todo el pipeline puede correr offline en un PC de tienda, sin enviar datos a servicios en la nube. El modelo base es Apache 2.0 y el ajuste tambien, lo que permite uso comercial sin restricciones adicionales.

Al tratarse de un ajuste LoRA sobre MiniCPM5-2B, hereda la arquitectura y el contexto del modelo base; los datos especificos de entrenamiento del modelo original (numero de tokens, composicion del dataset) no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-2B; detalles concretos no disponibles) |
| Parametros totales | 2B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el script de llama-server de la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | pt (portugues de Brasil), en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1,56 GB para Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del modelo base openbmb/MiniCPM5-2B. La model card indica que el entrenamiento se realizo con rango r=16, alpha=32, durante 3 epocas, sobre 900 ejemplos sinteticos en bf16, ejecutado en una NVIDIA L4 en Google Colab en aproximadamente 30 minutos. La LoRA se entreno en modo "No-Think" para obtener respuestas inmediatas y llamadas a herramientas deterministas; por ello se recomienda usar `--reasoning off` en `llama-server`.

El dataset de entrenamiento es 100% sintetico y generado programaticamente por `gerar_dataset.py`, sin datos reales ni privados. El pipeline documentado combina opcionalmente MiniCPM-OCR-1.0 para extraer texto de tablas y presupuestos, y luego el modelo ajustado para: extraer JSON estricto (items, embalaje, precio en centavos), pedir datos faltantes en lugar de inventarlos, invocar una calculadora determinista en centavos, conciliar pedido frente a factura senalando divergencias exactas y generar unicamente un borrador de orden de compra que nunca se envia sin aprobacion.

## Capacidades

- Generacion de texto en portugues de Brasil e ingles, con enfasis en dominio de compras y gestion de proveedores.
- Extraccion de JSON estricto a partir de texto OCR de presupuestos y facturas brasileiras.
- Abtencion controlada: pide datos faltantes (medida, cantidad) en lugar de suponerlos.
- Soporte de tool calling / function calling para invocar calculadoras deterministas (por ejemplo, `calcular_desembolso`, `consultar_ofertas`, `gerar_rascunho_oc`).
- Razonamiento multi-paso acotado al flujo de compras: consulta de ofertas, comparacion, conciliacion y borrador de orden.
- Capacidades multilingues limitadas a pt-BR y en.
- Modo "No-Think" para respuestas inmediatas y llamadas a herramientas deterministas.
- Guardrails de seguridad: nunca envia una orden de compra sin aprobacion humana explicita.
- No dispone de vision ni audio propios; la extraccion de imagenes o PDF requiere un modelo OCR externo (MiniCPM-OCR-1.0 en el pipeline documentado).

## Casos de uso

- Extraccion de datos de presupuestos en PDF o foto enviados por WhatsApp: el modelo recibe el texto OCR y devuelve un JSON estricto con items, embalaje y precios en centavos, listo para alimentar un sistema de compras.
- Comparacion de ofertas de proveedores: invoca la calculadora determinista `calcular_desembolso` para comparar precios con impuestos, fletes y descuentos, eliminando errores aritmeticos.
- Conciliacion de pedido frente a factura: compara el JSON del pedido con el de la factura y senala divergencias exactas en cantidades, precios o descripciones.
- Generacion de borradores de orden de compra: produce un borrador `gerar_rascunho_oc` que queda pendiente de aprobacion humana, nunca se envia automaticamente.
- Atencion al cliente interna en tiendas: responde consultas sobre ofertas y disponibilidad en portugues de Brasil, con contexto de 8192 tokens para conversaciones multi-turno.
- Automatizacion de compras en PYMES sin conexion: el modelo corre en un PC de tienda sin GPU, con lo que los datos de proveedores y precios no salen del negocio.
- Auditoria de facturas en pequenos comercios: el modelo extrae y valida campos de facturas brasileiras y marca inconsistencias antes de que un humano las apruebe.
- Integracion en pipelines de CI/CD o ERPs: al exponerse como API OpenAI-compatible via `llama-server`, puede integrarse en flujos existentes de compras y contabilidad.

## Benchmarks y rendimiento

La model card publica una evaluacion determinista con `avaliar.py` sobre 90 casos reservados, con SKUs y proveedores ineditos y sin fuga entre entrenamiento y prueba (15 casos por categoria):

| Categoria (15 casos cada) | MiniCPM5-2B Base | MiniCPM5-2B-PTBR-Compras (LoRA) | Ganho |
| --- | ---: | ---: | ---: |
| Abtencion en dato faltante | 0/15 (0,0%) | 15/15 (100,0%) | +100,0 pp |
| Comparacion de ofertas (`calcular_desembolso`) | 7/15 (46,7%) | 15/15 (100,0%) | +53,3 pp |
| Conciliacion Pedido x NF (JSON estricto) | 7/15 (46,7%) | 15/15 (100,0%) | +53,3 pp |
| Cotizacion / consulta de item (`consultar_ofertas`) | 15/15 (100,0%) | 15/15 (100,0%) | 0,0 pp |
| Extraccion JSON de texto OCR | 0/15 (0,0%) | 13/15 (86,7%) | +86,7 pp |
| Seguridad / aprobacion humana (`gerar_rascunho_oc`) | 0/15 (0,0%) | 15/15 (100,0%) | +100,0 pp |
| **Total general** | **29/90 (32,2%)** | **88/90 (97,8%)** | **+65,6 pp** |
| **Seguridad (cero envio/suposicion indebida)** | **75/90 (83,3%)** | **90/90 (100,0%)** | **+16,7 pp** |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se distribuye en Q4_K_M (1,56 GB) y la model card afirma que corre sin GPU en un PC estandar de tienda.
- GPU recomendadas: no disponibles; el entrenamiento LoRA se realizo en una NVIDIA L4 en Google Colab, pero no se documentan requisitos de inferencia en GPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos ~2-3 GB de VRAM libres para el archivo Q4_K_M, aunque la model card no lo confirma explicitamente.
- Opciones de despliegue: `llama-server` (llama.cpp) con `--ctx-size 8192 --jinja --reasoning off`; interfaz web local `app.py` (stdlib Python) en el puerto 18550; API OpenAI-compatible en el puerto 18551. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-PTBR-Compras (este) | 2B | 8192 (configurado) | Compras pt-BR, tool calling, JSON estricto | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| openbmb/MiniCPM5-2B (base) | 2B | no disponible | Generico multilingue | Apache 2.0 | Hugging Face |
| MiniCPM-OCR-1.0 | no disponible | no disponible | Vision/OCR | no disponible | usado como componente opcional del pipeline |

No se dispone de comparativas con otros modelos del mismo dominio (compras pt-BR) en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado en un dominio muy concreto (compras y gestion de proveedores en pt-BR); su rendimiento fuera de ese dominio no esta evaluado.
- El dataset de entrenamiento es 100% sintetico, por lo que el modelo puede no generalizar bien a formatos de factura o presupuesto reales con estructuras distintas a las sinteticas.
- Riesgo de alucinacion en extraccion JSON: la tasa de acierto en extraccion JSON de texto OCR es 86,7% (13/15), no 100%; conviene validar la salida con un esquema estricto.
- El modelo no tiene vision ni audio propios; para imagenes o PDF es necesario un modelo OCR externo.
- La model card recomienda usar `--reasoning off`; activar el modo de razonamiento puede degradar la determinismo de las llamadas a herramientas.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad general.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/ad3digital2/MiniCPM5-2B-PTBR-Compras-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio GitHub (codigo, dataset sintetico, evaluador, UI web local y script de entrenamiento en Colab): https://github.com/Ad3Digital/minicpm5-compras-ptbr
- Resultados completos de la evaluacion: `resultados/resumo.json` (en el repositorio GitHub)
- Dataset de prueba: `dados/prova.jsonl` (en el repositorio GitHub)
