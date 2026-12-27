# LoLR-AI/LoLR-TaxLexis-beta-v0.8

## Resumen
LoLR-TaxLexis (beta v0.8) es un modelo de lenguaje de dominio especifico para fiscalidad internacional desarrollado por LoLR.AI (Beijing Luoge Data Technology Co., Ltd.). Deriva de Qwen4-35B-A3B y se distribuye en tres cuantizaciones GGUF para inferencia local, con soporte para chino, ingles y japones. Su proposito es asistir a asesores fiscales, equipos financieros, gestores de patrimonios, academicos y desarrolladores en la organizacion de hechos de transacciones transfronterizas, la comparacion de reglas entre jurisdicciones y la redaccion de borradores de trabajo revisables.

La propuesta tecnica combina una arquitectura de expertos mezclados (MoE) de 35B parametros activados dinamicamente con 20B de pesos de conocimiento N-Gram y un modelo de memoria dedicado de 1,7B, lo que da un total nominal de 56,7B parametros. Segun la documentacion del autor, el despliegue completo previsto requiere componentes adicionales no incluidos en el repositorio GGUF: un arnes de dominio (Harness), el motor TaxEngine, una biblioteca normativa externa y herramientas de calculo. El repositorio ocupa 147,5 GB.

El modelo resulta relevante para quienes necesitan analisis fiscal transfronterizo reproducible en local, con la salvedad de que la version beta no ha superado evaluaciones de calidad regulatoria ni de contexto largo. La licencia no consta en los metadatos publicos del Hub y la model card remite a ficheros de licencia en el repositorio que exigen acuerdo previo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (expertos mezclados) sobre Qwen4-35B-A3B, con 20B de pesos N-Gram y 1,7B de memoria dedicada (no disponibles en el GGUF) |
| Parametros totales | 56.376.690.560 (~56,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplos de la model card usan `-c 4096`) |
| Tipos de cuantizacion | GGUF: Q4_K_M (33,60 GiB), Q6_K (47,79 GiB), Q8_0 (55,87 GiB) |
| Idiomas soportados | chino (zh), ingles (en), japones (ja) |
| Licencia | no disponible en metadatos; existen ficheros LICENSE.md, LICENSE_EN.md, NOTICE y COMMERCIAL_LICENSE.md en el repositorio |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se apoya en Qwen4-35B-A3B, un MoE con 35B parametros en grosor completo del que solo se activa una fraccion por token. Sobre esa base, LoLR.AI describe una arquitectura de "razonamiento hibrido de dominio" que separa el conocimiento estable de la razon descendente dependiente de contexto: 20B de pesos N-Gram capturan asociaciones frecuentes entre tokens consecutivos y 1,7B de parametros pertenecen a un modelo de memoria pensado para representar heuristicas de expertos. La inferencia real en los ficheros GGUF solo incluye la parte de 35B mas su representacion de conocimiento, segun la propia model card.

No se han publicado detalles sobre corpus de entrenamiento, numero de tokens vistos, composicion del dataset ni si se empleo RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La model card menciona un proceso interno de "RSI de iteracion controlada" para actualizar las reglas de revision fuera de linea, con evaluacion y tests de regresion, pero sin especificar metodos de entrenamiento.

## Capacidades
- Generacion de texto, razonamiento fiscal y sintesis de normativa en chino, ingles y japones.
- Analisis de contratos transfronterizos: identificacion de partes, pagos, condiciones y clasificacion de retribuciones (cánones, servicios, licencias).
- Organizacion de cuestiones de tributacion internacional: establecimiento permanente, retenciones fiscales, credito fiscal extranjero, precios de transferencia, BEPS y minimo global.
- Comparacion de tratados de doble imposicion: beneficiario efectivo, clasificacion de rentas y distincion entre categorias.
- Analisis de cuestiones de IVA/GST, comercio electronico, residencia fiscal individual, renta extranjera y CRS.
- Redaccion de borradores de trabajo con hechos, hipotesis, citas de constancia y preguntas abiertas.
- Formato conversacional compatible con endpoints (tag `endpoints_compatible`).
- No se documenta tool calling, uso de agentes, modo pensamiento (etiquetas think), vision ni audio.

## Casos de uso
- Asistencia en contratos de licencia y soporte: el modelo descompone un contrato mixto en pagos independientes y propone clasificaciones candidatas, dejando explicitas las condiciones a confirmar antes de calcular retenciones.
- Redaccion de borradores de analisis para equipos fiscales: produce esquemas con hechos, hipotesis, normativa aplicable y lagunas de informacion para que un profesional revise, lo que acelera el trabajo de consultoras y departamentos legales.
- Investigacion de tratados de doble imposicion: permite comparar articulos sobre beneficiario efectivo o rentas empresariales entre jurisdicciones y detectar diferencias de clasificacion.
- Soporte a asesores fiscales y gestoria: sirve como asistente local para preparar preguntas a clientes y listas de verificación antes de un analisis formal.
- Desarrollo de asistentes especializados: un desarrollador puede integrar el GGUF en un flujo propio (con `llama-server`) para consultas de dominio, siempre que combine el modelo con reglas y calculadoras propias.
- Formacion y ensenanza: permite generar casos practicos y explicaciones multilingues (chino, ingles, japones) sobre supuestos transfronterizos para aulas o materiales internos.
- Atencion de dudas corporativas en finanzas: analisis preliminar de pagos al exterior, retenciones y obligaciones informativas, siempre con revision humana posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que la validacion realizada (arranque y pruebas basicas de inferencia) no mide exactitud profesional ni calidad en contexto largo.

## Requisitos de hardware
- Q4_K_M (33,60 GiB): requiere aproximadamente 36-40 GB de VRAM/RAM para cargar en memoria; permite ejecucion en 2x RTX 4090 (48 GB combinados) o A100 40GB y superiores. Como opcion alternativa, inferencia con offload parcial en CPU si hay suficiente RAM del sistema (64 GB recomendados).
- Q6_K (47,79 GiB): recomendado solo en GPU de 80 GB (A100 80GB, H100) o configuraciones multi-GPU con al menos 50 GB.
- Q8_0 (55,87 GiB): necesidades similares a Q6_K con mayor margen; GPUs de 80 GB o multi-GPU.
- Requiere memoria adicional para KV cache y concurrencia; la documentacion sugiere empezar con contextos de 4096 tokens y validar incrementos.
- Motor de ejecucion: llama.cpp (llama-cli, llama-server). Compatibilidad con vLLM, Ollama o TGI no esta documentada para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LoLR-TaxLexis beta v0.8 | 56,7B totales (35B MoE + 20B N-Gram + 1,7B memoria) | no disponible | zh, en, ja | no disponible (comercial bajo acuerdo) | Especializado en fiscalidad internacional |
| Qwen4-35B-A3B | 35B (MoE) | no disponible | multilingue | no disponible en esta busqueda | Modelo base del que deriva TaxLexis |
| Otros modelos fiscales especializados | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la informacion disponible |

## Limitaciones y advertencias
- Modelo en version beta (v0.8): las pruebas realizadas son de arranque e inferencia basica, sin validacion de calidad en el dominio.
- Riesgo alto de alucinacion en citas normativas, tasas, plazos y articulos; la model card advierte explicitamente de que puede confundir reglas o generar referencias erroneas.
- No debe usarse como fuente de asesoramiento fiscal, legal o de inversion; los resultados son material de investigacion y apoyo profesional.
- La licencia no consta en los metadatos del Hub y el uso comercial exige acuerdo previo segun COMMERCIAL_LICENSE.md, un requisito restrictivo para produccion.
- Solo soporta chino, ingles y japones; no hay soporte documentado de espanol ni de otras lenguas.
- El arnes (Harness), TaxEngine, memoria de 1,7B, base normativa externa y herramientas de calculo no estan incluidos en el GGUF; la model card recomienda integrarlos para un uso completo.
- La fecha de creacion y ultima actualizacion (diciembre de 2026) indican un repositorio recien publicado, sin historicos de versiones estables ni evaluaciones independientes.
- En despliegues compartidos, el ejemplo de servidor solo escucha en localhost; se recomienda autenticacion, aislamiento y control de acceso.

## Enlaces
- Hugging Face: https://huggingface.co/LoLR-AI/LoLR-TaxLexis-beta-v0.8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado mas enlaces en la informacion disponible.
