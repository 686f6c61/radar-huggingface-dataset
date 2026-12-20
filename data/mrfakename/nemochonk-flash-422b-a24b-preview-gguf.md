# mrfakename/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es la version cuantizada en formato GGUF del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario mrfakename. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con aproximadamente 422.000 millones de parametros totales y unos 24.000 millones activos por token, disenado por Mistral bajo la arquitectura interna "mistral5". El modelo original forma parte de la familia Mistral 5 y esta pensado para cargas conversacionales y de razonamiento con una ventana de contexto de hasta 1 millon de tokens.

La relevancia de este repositorio es que ofrece cuantizaciones listas para usar con llama.cpp, incluyendo una variante MXFP4_MOE que preserva sin perdidas los expertos enrutados nativos en MXFP4 de Mistral, lo que reduce el peso de 1504 GB del repositorio completo a unos 233 GB en la cuantizacion recomendada. Ademas, el modelo emplea innovaciones poco habituales como atencion lineal Gated DeltaProduct, conexiones residuales anchas de tres flujos y un enrutador MoE con sesgo en espacio logit.

Es importante senalar que la arquitectura "mistral5" no esta todavia integrada en el llama.cpp upstream, por lo que es necesario compilar una bifurcacion especifica (fakerybakery/llama.cpp, rama nemochonk) para ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral5 (transformer MoE con atencion lineal Gated DeltaProduct, Wide Residual de 3 flujos, NoPE Sparse MQA + DSA Lightning Indexer, Latent Shortcut MoE) |
| Parametros totales | 422.234.747.435 (~422B) |
| Parametros activos | ~24B (MoE) |
| Longitud de contexto | 1 millon de tokens (modelo base); ejemplos de ejecucion con 32.768 |
| Tipos de cuantizacion | MXFP4_MOE (recomendada), Q3_K_M, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (dividido en shards de <=40 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura mistral5, que combina atencion lineal Gated DeltaProduct con P=3 pasos Householder y decay_lower_bound=-20.0, conexiones residuales anchas de tres flujos (Wide Residual), atencion NoPE Sparse MQA con un indexador DSA Lightning Indexer, un MoE con Latent Shortcut y sesgo de enrutador en espacio logit, y activaciones Clamped ReLU². El modelo es de tipo MoE con ~422B parametros totales y ~24B activos por token, lo que permite un coste de inferencia por token mucho menor que el de un modelo denso de ese tamano.

La cuantizacion GGUF de mrfakename mantiene sin cuantizar (F32/BF16) los tensores sensibles de control, enrutamiento e indexacion (indexer.*, wide_res*, ssm_alpha, ssm_beta, ssm_conv1d, ffn_gate_inp), y mantiene las proyecciones latentes del MoE (ffn_routed_down, ffn_routed_up) a Q8_0 o superior. La variante MXFP4_MOE conserva los expertos enrutados nativos en MXFP4 sin perdidas y cuantiza los no-expertos a Q8_0. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y matematicas (el ejemplo de la model card consulta cuantos primos hay por debajo de 100).
- Capacidad de contexto muy largo (hasta 1M tokens en el modelo base).
- Soporte de tool calling y function calling a traves de plantilla Jinja (--jinja en llama.cpp).
- Capacidad de agentes y razonamiento multi-paso (por el diseno conversacional y la ventana extensa).
- El modelo base incluye proyector de vision (mmproj) y cabeza de decodificacion especulativa (mtp_*), aunque no se incluyen en estos GGUF (son solo texto).
- Atencion lineal que reduce el coste computacional frente a atencion cuadratica en contextos largos.

## Casos de uso

- Atencion al cliente automatizada: con hasta 1M tokens de contexto en el modelo base, puede gestionar conversaciones multi-turno muy largas manteniendo el historial completo sin truncar, y su soporte multilingue en diez idiomas cubre mercados internacionales.
- Generacion de codigo en produccion: soporta tool calling via plantilla Jinja, integrable en pipelines de CI/CD con llama-server en modo compatible con la API de OpenAI.
- Asistentes de investigacion con documentos extensos: la ventana de 1M tokens permite ingerir libros, informes o bases de codigo completos en una sola pasada.
- Razonamiento matematico y analisis tecnico: el ejemplo de la model card (primos por debajo de 100) ilustra su uso para consultas de calculo y logica.
- Despliegue en entornos con recursos limitados mediante cuantizacion: la variante MXFP4_MOE (233 GB) o Q3_K_M (210 GB) permite servir el modelo en infraestructura con menos VRAM que el BF16 original.
- Servidores conversacionales self-hosted: llama-server con --jinja expone un endpoint compatible con OpenAI para integrar en aplicaciones existentes.
- Agentes multi-paso: la combinacion de contexto largo y tool calling lo hace adecuado para agentes que encadenan llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. MXFP4_MOE ~233 GB, Q3_K_M ~210 GB, Q4_K_M ~264 GB, Q6_K ~347 GB, Q8_0 ~449 GB. Con ~24B parametros activos, la memoria de trabajo adicional por token es menor que en un modelo denso de 422B.
- GPU recomendadas: no se especifican en la informacion; por tamano, se requiere un nodo multi-GPU de gama alta (varios A100/H100 de 80 GB, o configuraciones equivalentes) para cualquiera de las cuantizaciones.
- No cabe en GPU consumer: incluso la cuantizacion mas pequena (Q3_K_M, 210 GB) excede la VRAM de cualquier GPU consumer individual (RTX 4090 = 24 GB).
- Opciones de despliegue: llama.cpp (rama nemochonk de fakerybakery, con soporte CUDA o Metal), llama-cli y llama-server (API compatible con OpenAI).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GGUF | ~422B total / ~24B activos | 1M (base) | mistral-5-ecosystem-open-weight-license | GGUF en HF |
| NemoChonk-Nano-95B-A7B-Preview-GGUF | ~95B total / ~7B activos | no disponible | misma licencia (familia Mistral 5) | GGUF en HF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | ~422B total / ~24B activos | 1M | mistral-5-ecosystem-open-weight-license | pesos originales en HF |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una bifurcacion especifica de llama.cpp (fakerybakery/llama.cpp, rama nemochonk); no funciona con llama.cpp upstream.
- Los GGUF son solo texto: no incluyen el proyector de vision (mmproj) ni la cabeza de decodificacion especulativa (mtp_*).
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y puede imponer restricciones de uso comercial; hay que revisar LICENSE.md antes de desplegar en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- El enorme tamano (>=210 GB) limita su despliegue a infraestructura multi-GPU de gama alta.
- La cuantizacion Q6_K y Q8_0 parten de expertos originalmente en MXFP4, por lo que no recuperan precision mas alla de la fuente.
- Los ejemplos de ejecucion usan -c 32768 aunque el modelo base admite 1M de contexto; el rendimiento real con contextos muy largos no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Version HF Transformers: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF
- Bifurcacion llama.cpp (rama nemochonk): https://github.com/fakerybakery/llama.cpp/tree/nemochonk
- Hermano Nano 95B GGUF: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia: LICENSE.md en el repositorio del modelo
