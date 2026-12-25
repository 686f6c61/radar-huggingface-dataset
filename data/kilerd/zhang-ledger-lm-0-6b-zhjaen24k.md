# Kilerd/zhang-ledger-lm-0.6b-zhjaen24k

## Resumen

`zhang-ledger-lm-0.6b-zhjaen24k` es un modelo de lenguaje ultraligero especializado en contabilidad por partida doble, desarrollado por Kilerd y ajustado (fine-tuned) a partir de `Qwen/Qwen3-0.6B`. Su propósito es convertir texto libre, recibos OCR, extractos bancarios y alertas SMS/email en asientos contables estructurados compatibles con Zhang Accounting y Beancount, adaptándose dinámicamente a cualquier plan de cuentas (Chart of Accounts) mediante decodificación restringida con GBNF o JSON Schema.

La innovación principal es una poda de vocabulario sin pérdida verificada matemáticamente: reduce el vocabulario de 151.936 a 24.576 tokens (-83,82%) preservando el cierre del árbol de merges BPE, los 256 bytes base y los 26 tokens especiales de Qwen3, con 0 discrepancias en 8.507 pruebas de ida y vuelta en inglés, chino y japonés. Esto permite un GGUF `Q4_K_M` de solo 272 MB, pensado para contabilidad personal y de pequeñas empresas en dispositivos móviles y de escritorio.

El modelo se entrenó exclusivamente con datos abiertos de licencia permisiva para uso comercial (Overture Maps Places, SROIE, CORD-v2, Katanaml Invoices, DoDataThings, CC0 y aumentación sintética), sin datos personales de contabilidad ni datasets no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parametros totales | 465.633.280 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | BF16 (safetensors, 888 MB) y `Q4_K_M` GGUF (272 MB); se probo `IQ3_XS` (192 MB) con caida de precision |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF (`Q4_K_M`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer decoder-only de 0,6B parametros, y aplica una poda de vocabulario de 151.936 a 24.576 tokens. La poda preserva la clausura del arbol de merges BPE, los 256 bytes base y los 26 tokens especiales de Qwen3, manteniendo el formato exacto de la plantilla de chat con `enable_thinking=False`. Segun la model card, la verificacion de ida y vuelta `decode(encode(x))` arroja 0 discrepancias sobre 8.507 muestras en ingles, chino y japones, con una ratio media de tokens de 1,0109x.

El ajuste fino se realizo sobre datos abiertos de licencia permisiva para uso comercial: Overture Maps Places (CDLA-Permissive-2.0), DoDataThings (MIT), SROIE (MIT), Katanaml Invoices (MIT), CORD-v2 (CC-BY-4.0), prototipos CC0 y aumentacion sintetica con pesos abiertos. El entrenamiento alinea la salida con una representacion intermedia (IR) de partida doble de 12 claves mediante GBNF/JSON Schema, e incluye centinelas de rechazo explicito (`__UNCERTAIN__`, `__PROPOSE_NEW__`), divisiones multi-leg, conversion de divisas (`@` / `@@`) y fechas relativas implicitas. No se detallan en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de asientos contables por partida doble en formato JSON estructurado compatible con Zhang Accounting y Beancount.
- Salida restringida por gramatica GBNF o JSON Schema para eliminar alucinaciones de cuentas contables.
- Adaptacion dinamica a cualquier plan de cuentas (CoA) pasado en el prompt del sistema, incluido CoA no vistas durante el entrenamiento.
- Procesamiento de canales de entrada heterogeneos: texto libre, recibos OCR limpios, OCR sucio (cortes de linea, ruido termico, confusiones de caracteres), alertas SMS/email y extractos bancarios.
- Divisiones multi-leg (un pago que se reparte entre varias cuentas) y conversion de divisas con tasas explicitas (`@` / `@@`).
- Fechas relativas implicitas y manejo de importes numericos exactos.
- Mecanismos de rechazo explicito mediante centinelas `__UNCERTAIN__` y `__PROPOSE_NEW__` para casos fuera de distribucion (OOT).
- Soporte multilingue en ingles, chino y japones.
- Modo de razonamiento desactivado por defecto (`enable_thinking=False`) para minimizar latencia en el borde.
- Integracion con servidores compatibles con OpenAI Chat Completions (`llama-server`, TGI).

## Casos de uso

- Contabilidad personal en movil: el modelo convierte fotos de recibos (via OCR) en asientos Beancount en un telefono, con 272 MB de huella en `Q4_K_M` y sin conexion a red, gracias a la poda de vocabulario que reduce el peso frente a un 0.6B sin podar.
- Gestion de gastos de pequenas empresas: procesa extractos bancarios y alertas SMS para categorizar transacciones contra el plan de cuentas activo de la empresa, usando GBNF para garantizar que ninguna cuenta inventada llegue al libro mayor.
- Pipelines de digitalizacion de facturas: integrado tras un OCR (SROIE, CORD-v2), extrae importes, fechas y desgloses multi-leg con precision numerica del 98,75% en BF16 y 0% de cuentas invalidas en la evaluacion publicada.
- Asistente conversacional de finanzas: responde en ingles, chino o japones a consultas sobre transacciones recientes, con contexto multi-turno y salida estructurada verificable.
- Automatizacion de conciliacion bancaria: el canal de bank feed obtiene un 74,48% de Top-1 en `Q4_K_M`, adecuado para preclasificar movimientos y marcar los dudosos con `__UNCERTAIN__` para revision humana.
- Aplicaciones de escritorio offline para contabilidad: despliegue con `llama-server` en local, sin dependencia de la nube, con latencia baja al ser un modelo de 0,6B y contexto de 4.096 tokens.
- Generacion de propuestas de cuentas nuevas: cuando el modelo detecta una categoria inexistente emite `__PROPOSE_NEW__`, lo que permite construir flujos de aprobacion del plan de cuentas en herramientas de gestion financiera.

## Benchmarks y rendimiento

Resultados publicados en `OpenLedger-Bench v1` (test ciego congelado, 0 fugas), sobre N = 2.000 transacciones ciegas (100% comercios no vistos, 30% CoA no vistas en EN/ZH/JA, 4 canales) y N = 371 pruebas de estres con OCR sucio:

| Variante | Formato / Disco | 5-Gate Valid | Balance Pass | Cuentas invalidas | Numerico exacto | Overall Top-1 | CoA vistas | CoA no vistas | OOT Refusal F1 | Multi-Leg Split F1 | OCR sucio Top-1 (N=371) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Base Qwen3-1.7B (zero-shot) | BF16 | 33,25% | — | — | — | 3,35% | 3,57% | 2,83% | 0,00% | — | — |
| Base Qwen3-4B (zero-shot) | BF16 | 90,75% | — | — | — | 43,90% | 46,64% | 37,50% | 1,20% | 29,20% | — |
| zhang-ledger-lm-0.6b-zhjaen24k (Q4_K_M) | GGUF (272 MB) | 99,10% | 99,50% | 0,00% | 98,55% | 83,70% | 85,86% | 78,67% | 78,53% | 79,57% | 86,25% |
| zhang-ledger-lm-0.6b-zhjaen24k (BF16) | Safetensors (888 MB) | 99,40% | 99,65% | 0,00% | 98,75% | 84,80% | 86,57% | 80,67% | 77,31% | 79,81% | 88,68% |

Desglose por idioma y canal (Q4_K_M, 272 MB): chino 88,91%, japones 83,59%, ingles 79,12%; texto libre 92,52%, OCR limpio 88,95%, OCR sucio 86,25%, email/SMS 78,53%, extracto bancario 74,48%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en `Q4_K_M` (272 MB de pesos) y alrededor de 1 GB en BF16 (888 MB de pesos), sin contar el contexto KV.
- GPU recomendadas: cualquier GPU consumer moderna; con 0,6B de parametros el modelo cabe en tarjetas de gama baja, integradas y en CPU. Se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 1-2 GB de VRAM libre; tambien en dispositivos moviles y equipos de escritorio sin GPU dedicada.
- Opciones de despliegue: `llama.cpp` / `llama-server` con GGUF `Q4_K_M` (ejemplo en la model card con `-c 4096`), Hugging Face Transformers con safetensors BF16, vLLM y TGI (el repo incluye `text-generation-inference` y `endpoints_compatible` en los tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card recomienda `Q4_K_M` como cuantizacion minima de produccion; con `IQ3_XS` (192 MB) la precision cae 8,8 puntos porcentuales en overall y 15,8 puntos en CoA no vistas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zhang-ledger-lm-0.6b-zhjaen24k` | 0,6B (465,6M en Hub) | No disponible (ejemplo con 4.096) | Contabilidad de partida doble, 3 idiomas, poda de vocabulario | Apache 2.0 | Hugging Face, GGUF y safetensors |
| `Kilerd/zhang-ledger-lm-1.7b` | 1,7B | No disponible | Misma tarea, mayor precision en escritorio | No disponible en la informacion | Hugging Face (referenciado en la model card) |
| Qwen3-0.6B base | 0,6B | No disponible | Proposito general | Apache 2.0 | Hugging Face |
| Qwen3-1.7B / Qwen3-4B base (zero-shot) | 1,7B / 4B | No disponible | Proposito general, evaluados como linea base en OpenLedger-Bench | Apache 2.0 | Hugging Face |

En la evaluacion publicada, el modelo de 0,6B ajustado supera ampliamente a las lineas base zero-shot de mayor tamano: 83,70% de Overall Top-1 frente al 43,90% de Qwen3-4B y el 3,35% de Qwen3-1.7B, con un 0% de cuentas invalidas frente a la ausencia de garantias estructurales de los modelos generales.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta disenado para parsing contable estructurado; su uso como asistente general de conversacion no esta respaldado por los benchmarks publicados.
- Riesgo de alucinacion controlado solo si se usa decodificacion restringida (GBNF/JSON Schema) y `enable_thinking=False`; sin esas restricciones las garantias de 0 cuentas invalidas no aplican.
- El canal de extractos bancarios es el mas debil (74,48% Top-1 en `Q4_K_M`), por lo que conviene revision humana en ese flujo.
- El ingles obtiene peor resultado que el chino y el japones (79,12% frente a 88,91% y 83,59%).
- La cuantizacion de 3 bits (`IQ3_XS`) degrada gravemente la precision; `Q4_K_M` es el minimo recomendado para produccion.
- El modelo no esta entrenado con datos personales de contabilidad ni con datasets ODbL o no comerciales, lo que reduce la cobertura de comercios y planes de cuentas reales fuera de las fuentes abiertas utilizadas.
- No se dispone de informacion sobre sesgos demograficos o culturales especificos, ni sobre el numero de tokens de entrenamiento o el uso de RLHF/DPO.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B impone sus propios terminos que conviene verificar antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kilerd/zhang-ledger-lm-0.6b-zhjaen24k
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Version de 1,7B: https://huggingface.co/Kilerd/zhang-ledger-lm-1.7b
- Proyecto Zhang Accounting: https://github.com/zhang-accounting/zhang
