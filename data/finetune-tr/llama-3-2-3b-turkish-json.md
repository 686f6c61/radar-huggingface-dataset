# finetune-tr/Llama-3.2-3B-Turkish-JSON

## Resumen

Llama-3.2-3B-Turkish-JSON (denominado internamente Llama-3.2-3B-TR-JSON-v1) es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el autor finetune-tr mediante QLoRA. Su proposito concreto es la extraccion de datos estructurados en turco: a partir de texto libre en turco (mensajes de WhatsApp o Instagram, facturas, reclamaciones de clientes, anuncios inmobiliarios, CV, resumenes de contratos, etc.) genera objetos JSON validos y ajustados a un esquema predefinido.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.212.749.824 parametros y una ventana de contexto heredada de la familia Llama 3.2 (no se especifica en la informacion disponible, aunque el modelo base soporta 128.000 tokens). La relevancia practica reside en que el ajuste eleva la validez JSON del 0 % al 100 % y la puntuacion global en su benchmark propio TR-JSON-Bench v1.0 del 60,4 % al 97,9 %, con una tasa de acierto del 100 % en la deteccion de campos ausentes devolviendo `null` en lugar de inventar valores.

Es un modelo pequeno (3B), distribuible en GPU de consumo, orientado a pipelines de extraccion de informacion en produccion para mercados de habla turca. Su licencia es la Meta Llama 3.2 Community License, con las restricciones que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con QLoRA |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2, que soporta 128.000 tokens) |
| Tipos de cuantizacion | GGUF (variante Q4_K_M publicada en el repo GGUF), 4-bit bnb en el entrenamiento (base unsloth/Llama-3.2-3B-Instruct-bnb-4bit); pesos en fp16/bf16 en el repo principal |
| Idiomas soportados | Turco (tr); el modelo base soporta multilingue, pero el ajuste esta orientado a turco |
| Licencia | llama3.2 (Meta Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo principal, 6,4 GB); GGUF en el repo finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.212.749.824 parametros con atencion causal estandar. Sobre esa base se aplico un ajuste fino supervisado con QLoRA: rango r=16, lora_alpha=32, adaptadores en 7 proyecciones lineales y enmascaramiento de la perdida solo en las respuestas (response-only loss masking), es decir, la perdida se calcula unicamente sobre los tokens del JSON objetivo, no sobre el prompt. El autor indica que el entrenamiento se realizo con la libreria Unsloth y su propio pipeline finetune.tr.

El conjunto de datos consta de 2.400 filas de entrenamiento, 200 de validacion y 80 de test no vistas pertenecientes a TR-JSON-Bench v1.0. Cubre 8 dominios de documentos y negocios en turco, con aproximadamente un 38 % de campos ausentes para ensenar al modelo a devolver `null` en lugar de alucinar valores. No se proporcionan datos sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO; el ajuste descrito es exclusivamente QLoRA supervisado.

## Capacidades

- Extraccion de datos estructurados en turco: genera JSON valido y ajustado a esquema a partir de texto libre.
- Dominios cubiertos: mensajes de pedido y envio de WhatsApp/Instagram, facturas y recibos de gasto, triaje de reclamaciones y soporte al cliente, anuncios inmobiliarios, CV y resumenes de candidatos, solicitudes de reunion, fichas de producto y resumenes de contratos.
- Modo de sistema orientado a `null`: el prompt de sistema recomendado por el autor instruye a extraer solo informacion explicita y devolver `null` en campos ausentes, evitando invenciones.
- Generacion de texto conversacional heredada del modelo base Instruct (chat con plantilla de mensajes de Llama 3.2).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; el modelo esta enfocado a salida JSON, no a agentes con herramientas.
- Razonamiento multi-paso y agentes: no disponible como capacidad documentada.
- Capacidades multilingues: el ajuste esta orientado al turco; el modelo base es multilingue pero el comportamiento tras el ajuste fuera del turco no esta documentado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Extraccion de pedidos desde mensajes de mensajeria: el modelo convierte mensajes de WhatsApp o Instagram en JSON con campos como `musteri_adi`, `telefon`, `sehir`, `urun`, `adet`, `toplam_tutar`, `odeme_tipi`, `acil` y `not`. Es adecuado porque el ajuste se entreno especificamente en ese dominio y obtiene un 99,6 % de puntuacion general en `whatsapp_siparis` en TR-JSON-Bench v1.0.
- Digitalizacion de facturas y recibos de gasto: a partir del texto de una factura en turco genera un objeto con `satici`, `vkn`, `fatura_no`, `tarih`, `kdv_orani`, `ara_toplam` y `genel_toplam`, con un 99,1 % en el dominio `fatura_gider`. Util para pipelines contables que necesitan datos estructurados antes de contabilizar.
- Triaje automatico de reclamaciones y soporte al cliente: clasifica y extrae `categoria`, `duygu`, `oncelik`, `siparis_no`, `iade_talebi` y `ozet`, con un 86,0 % en `musteri_destek`. Sirve para enrutar tickets a colas adecuadas y priorizar incidencias.
- Normalizacion de anuncios inmobiliarios: extrae los campos de un anuncio en texto libre a JSON (98,2 % en `emlak_ilani`), integrable en portales o CRMs que requieren fichas estructuradas.
- Parsing de CV y resumenes de candidatos: convierte texto de curriculum en JSON estructurado con un 100 % en `ozgecmis_cv`, adecuado para sistemas ATS que necesitan alimentar una base de datos de candidatos.
- Resumen estructurado de contratos y solicitudes de reunion: genera JSON con un 100 % en `sozlesme_ozeti` y `toplanti_talebi`, util para flujos internos de gestion documental y agenda.
- Ejecucion local en portatil o estacion de trabajo: al ser un modelo de 3B con variante GGUF Q4_K_M, puede desplegarse en GPU de consumo o incluso en CPU para prototipos y entornos con requisitos de privacidad de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor en TR-JSON-Bench v1.0 (80 filas de test no vistas):

| Metrica (TR-JSON-Bench v1.0, 80 test) | Base | Fine-tuned v1 | Diferencia |
|---|---:|---:|---:|
| Puntuacion general | 60,4 % | 97,9 % | +37,5 |
| Validez JSON pura | 0,0 % | 100,0 % | +100,0 |
| Coincidencia exacta de esquema | 72,5 % | 100,0 % | +27,5 |
| Precision de campos | 64,8 % | 94,7 % | +29,9 |
| Acierto en campos ausentes (`null`) | 98,9 % | 100,0 % | +1,1 |

Desglose por dominio (10 test por dominio):

| Dominio (10 test) | Base general | Fine-tuned general | Diferencia |
|---|---:|---:|---:|
| `emlak_ilani` | 67,6 % | 98,2 % | +30,6 |
| `fatura_gider` | 62,2 % | 99,1 % | +36,9 |
| `musteri_destek` | 28,0 % | 86,0 % | +58,0 |
| `ozgecmis_cv` | 45,1 % | 100,0 % | +54,9 |
| `sozlesme_ozeti` | 67,4 % | 100,0 % | +32,6 |
| `toplanti_talebi` | 73,1 % | 100,0 % | +26,9 |
| `urun_ozelligi` | 68,0 % | 100,0 % | +32,0 |
| `whatsapp_siparis` | 71,3 % | 99,6 % | +28,3 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Todos los datos anteriores proceden del benchmark propio del autor y de un conjunto de test de solo 80 filas, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,5 GB en fp16 (pesos de 3,2B parametros), aproximadamente 3,5-4 GB en cuantizacion 4-bit (Q4_K_M).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100, H100 o L40S para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en fp16 y en tarjetas de 6 GB o incluso CPU en cuantizacion Q4_K_M.
- Opciones de despliegue: transformers con `device_map="auto"`, Ollama (variante GGUF Q4_K_M publicada), llama.cpp (GGUF), text-generation-inference (TGI, etiqueta `text-generation-inference` presente en el repo) y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Turkish-JSON (este) | 3,2B | Heredado de Llama 3.2 (no disponible en la ficha) | Extraccion JSON en turco | Llama 3.2 Community | Hugging Face (safetensors + GGUF) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Chat general multilingue | Llama 3.2 Community | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Chat general multilingue | Apache 2.0 | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Chat general multilingue | Gemma Terms of Use | Hugging Face |

La ventaja de este modelo frente a los generalistas de 3B es la salida JSON estricta en turco (100 % de validez JSON en su benchmark, frente al 0 % del base). La contrapartida es que su rendimiento fuera del dominio JSON en turco no esta documentado y su licencia no es Apache 2.0, a diferencia de Qwen2.5. No se dispone de comparativas publicadas con otros modelos ajustados a JSON en turco.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Llama 3.2 hereda los sesgos del modelo base, no evaluados en la ficha.
- Riesgo de alucinacion: el ajuste reduce el riesgo de inventar campos ausentes (100 % de acierto en `null` en su benchmark), pero la evaluacion se limita a 80 filas de test; en entradas fuera de distribucion el riesgo persiste.
- Limitaciones de contexto o idioma: el ajuste esta orientado exclusivamente al turco; el comportamiento en otros idiomas no esta documentado. La longitud de contexto efectiva no se especifica.
- Restricciones de licencia: Meta Llama 3.2 Community License, con las restricciones de uso comercial, atribucion ("Built with Llama") y politicas de uso aceptable de Meta; no es una licencia permisiva tipo Apache 2.0.
- Caveat para produccion: el benchmark TR-JSON-Bench v1.0 es propio del autor, con 80 filas de test (10 por dominio), por lo que las metricas del 100 % deben validarse en un conjunto representativo del caso de uso real. El autor recomienda usar el prompt de sistema con instruccion explicita de devolver `null`; sin ese prompt el comportamiento puede degradarse. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no cuenta con validacion externa de la comunidad.
- El identificador del repositorio en Hugging Face (finetune-tr/Llama-3.2-3B-Turkish-JSON) difiere del nombre usado en la model card y en los ejemplos (finetune-tr/Llama-3.2-3B-TR-JSON-v1 y su variante GGUF), lo que puede causar errores al copiar los comandos de ejemplo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetune-tr/Llama-3.2-3B-Turkish-JSON
- Variante GGUF (referenciada en la model card): https://huggingface.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Base cuantizada usada en el entrenamiento: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Sitio del autor: https://finetune.tr
- Herramienta de entrenamiento del autor: https://github.com/fuatsinecek/finetune-fit
