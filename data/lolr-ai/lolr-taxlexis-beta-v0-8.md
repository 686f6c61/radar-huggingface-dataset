# LoLR-AI/LoLR-TaxLexis-beta-v0.8

## Resumen
LoLR-TaxLexis Beta v0.8 es un modelo de lenguaje especializado en fiscalidad internacional desarrollado por LoLR.AI (罗格科技, Pekín). Se presenta como una arquitectura hibrida propietaria denominada "razonamiento hibrido de dominio", que combina un modelo base MoE de 35B, un componente de pesos de conocimiento N-Gram de 20B y un modelo de memoria especializada de 1,7B, sumando un total declarado de 56,7B de parametros.

El modelo esta disenado para tareas de asesoramiento fiscal transfronterizo: clasificacion de pagos, convenios de doble imposicion, precios de transferencia, BEPS, impuesto minimo global, VAT/GST y CRS. Es relevante porque propone un enfoque poco habitual de separar conocimiento estatico (N-Gram) de razonamiento dinamico (MoE) dentro de un mismo sistema, acompanado de un arnes de escritorio (Harness) con motor de reglas cerrado.

La version publicada es una beta (v0.8) con pesos unicamente en formato GGUF y tres niveles de cuantizacion. El autor advierte explicitamente de que la validacion realizada solo cubre arranque e inferencia basica, no precision profesional ni estabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida propietaria: MoE de 35B + pesos de conocimiento N-Gram de 20B + modelo de memoria de 1,7B |
| Parametros totales | 56.376.690.560 (56,7B, segun metadatos del Hub) |
| Parametros activos | No disponible (el MoE de 35B activa expertos de forma dispersa, pero no se publica el numero de parametros activos por token) |
| Longitud de contexto | No disponible (los ejemplos de la model card usan `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (33,60 GiB), Q6_K (47,79 GiB), Q8_0 (55,87 GiB) |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja) |
| Licencia | No disponible en metadatos; el repositorio remite a `LICENSE.md`, `LICENSE_EN.md` y `COMMERCIAL_LICENSE.md`, y exige contrato previo para uso comercial |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La arquitectura, denominada por el autor "razonamiento hibrido de dominio", se organiza en cuatro componentes. El primero es un modelo base de dominio de 35B de tipo MoE que selecciona expertos segun la entrada y se encarga de la interpretacion semantica de contratos y la comparacion de interpretaciones. El segundo es un componente de 20B de "pesos de conocimiento N-Gram" que codifica asociaciones entre tokens adyacentes para representar conceptos y hechos frecuentes, separando el conocimiento estable del razonamiento dependiente de contexto.

El tercer componente es un modelo de memoria de 1,7B que almacena heuristicas expertas reutilizables (por ejemplo, dividir obligaciones en contratos mixtos antes de revisar el alcance de los derechos). El cuarto es un bucle de iteracion controlada (RSI) que recoge errores en revisiones en linea, permite actualizar fuentes normativas y propone mejoras en metodos de verificacion que pasan por evaluacion independiente, pruebas de regresion y aprobacion antes de publicarse; el autor afirma que ninguna conversacion modifica los pesos publicados.

El modelo base declarado es Qwen4-35B-A3B, segun la model card. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se emplearon RLHF o DPO. El sistema completo integra ademas un motor de reglas propietario y cerrado (LoLR TaxLexis Engine) dentro de una aplicacion de escritorio con codigo cliente abierto, que gestiona rutas de decision rapida (reglas y calculadora) y rutas de razonamiento profundo (el modelo) con verificacion conjunta antes de entregar resultados.

## Capacidades
- Generacion de texto y analisis de documentos fiscales en chino, ingles y japones.
- Razonamiento multi-paso sobre contratos: extraccion de hechos, identificacion de partes, importes, moneda y periodo.
- Clasificacion de pagos transfronterizos (licencias de software, servicios tecnicos, cánones, intereses, dividendos).
- Analisis de convenios de doble imposicion: beneficiario efectivo, clasificacion de rentas, establecimiento permanente, precios de transferencia, BEPS, impuesto minimo global.
- Soporte para cuestiones de VAT/GST, comercio electronico transfronterizo, residencia fiscal de personas fisicas, rentas extranjeras y CRS.
- Elaboracion de listas de entrevista, notas de analisis de casos y explicaciones multilingues.
- Uso en modo conversacional por turnos y como servidor HTTP local compatible con el ecosistema llama.cpp.
- Integracion con el arnes de escritorio LoLR TaxLexis Harness para flujos completos de verificacion, calculo y trazabilidad de citas legales.
- No se declaran capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Revision de contratos transaccionales: extraer partes, importes, moneda y periodo de un contrato y proponer clasificaciones candidatas de cada pago, indicando que hechos del contrato cambiarian la conclusion.
- Analisis de pagos transfronterizos: distinguir canones de licencia de servicios tecnicos en contratos mixtos y senalar la documentacion adicional necesaria antes de aplicar retenciones.
- Precios de transferencia y BEPS: estructurar comparaciones entre jurisdicciones y resumir los puntos de analisis pendientes de validar contra fuentes oficiales.
- Residencia fiscal de personas fisicas: organizar los dias de estancia, vinculos economicos y criterios adicionales relevantes en un caso de doble residencia, en chino, ingles o japones.
- Preparacion de entrevistas de asesoria: generar cuestionarios estructurados para asesores fiscales antes de una reunion con cliente, separando hechos confirmados de hipotesis.
- Apoyo a docencia e investigacion: producir explicaciones multilingues de conceptos de fiscalidad internacional y notas de casos con supuestos explicitos.
- Integracion en aplicaciones de escritorio especializadas: servir como motor de razonamiento opcional dentro del arnes LoLR TaxLexis mediante un endpoint HTTP local.
- Borradores de analisis para revision profesional: redactar memorandos que distinguen importes verificables, citas normativas y lagunas de informacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la validacion de la beta v0.8 se limita a arranque e inferencia basica, y que la regresion completa de calidad de Q6_K y Q8_0 esta pendiente.

## Requisitos de hardware
- VRAM o RAM estimada para inferencia: 33,60 GiB de disco para Q4_K_M, 47,79 GiB para Q6_K y 55,87 GiB para Q8_0, mas memoria adicional para contexto, cache KV y peticiones concurrentes.
- Q4_K_M necesita aproximadamente 36,1 GB de espacio en disco segun la model card; para cargarlo en memoria o VRAM hace falta una cantidad equivalente o superior, mas margen.
- En GPU consumer de 24 GB no cabe la cuantizacion mas ligera (Q4_K_M, 33,6 GiB); seria necesario dividir carga entre CPU y GPU o usar configuraciones multi-GPU.
- GPUs adecuadas: el fabricante no publica una lista recomendada. Por tamano de pesos, el modelo encaja en servidores con A100 80 GB, H100 80 GB o configuraciones multi-GPU; no disponible informacion especifica de latencia o throughput.
- Opciones de despliegue: llama.cpp, con `llama-cli` para modo conversacional y `llama-server` para servicio HTTP local (compatible con endpoints). Integracion con LoLR TaxLexis Harness en escritorio. El resto de backends (vLLM, TGI, Ollama) no se mencionan; no disponible.
- Latencia y throughput: no disponibles.
- En el arnes de escritorio, el modelo puede consumirse tambien como servicio remoto sin descargar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LoLR-TaxLexis Beta v0.8 | 56,7B totales (MoE 35B + N-Gram 20B + memoria 1,7B) | No disponible | No disponible (contrato comercial previo) | GGUF en Hugging Face | Especializado en fiscalidad internacional; zh, en, ja |
| Qwen4-35B-A3B | 35B (MoE, A3B) | No disponible | Segun el modelo base citado por LoLR | Hugging Face | Modelo base declarado; generalista |
| Otros modelos fiscales o legales de dominio | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion |

No se han encontrado en la informacion proporcionada alternativas de dominio con especificaciones comparables; la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias
- Beta experimental: la validacion cubre solo arranque e inferencia basica; no hay garantias de precision profesional, calidad en contexto largo ni estabilidad en produccion.
- Riesgo de alucinacion documentada por el propio autor: el modelo puede confundir reglas o generar citas normativas erroneas; las tasas, convenios y plazos deben verificarse contra fuentes oficiales vigentes.
- El componente N-Gram aporta conocimiento interno, pero la procedencia y vigencia de la normativa exige consultar textos autoritativos.
- No es asesoramiento fiscal, legal ni de inversion; no debe usarse para declaraciones, presentaciones regulatorias o decisiones relevantes sin revision profesional.
- Cobertura linguistica limitada a chino, ingles y japones; no se declara castellano.
- Licencia no disponible en los metadatos del Hub; el uso comercial requiere contrato previo segun `COMMERCIAL_LICENSE.md`, y el arnes y motor incorporado tienen sus propias condiciones.
- El motor de reglas (Engine) es de codigo cerrado e indispensable para el flujo completo; el GGUF aislado solo ofrece analisis preliminar.
- Requisitos de memoria elevados (al menos ~34 GiB solo para cargar los pesos en Q4_K_M) que excluyen su despliegue en GPUs consumer de 24 GB sin offloading.
- El modelo puede procesar documentos sensibles; el autor recomienda no usar datos reales de clientes en las pruebas ni publicar identificadores, correos bancarios o claves.
- Sesgos conocidos: no disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LoLR-AI/LoLR-TaxLexis-beta-v0.8
- Archivos del modelo: https://huggingface.co/LoLR-AI/LoLR-TaxLexis-beta-v0.8/tree/main
- Discusiones: https://huggingface.co/LoLR-AI/LoLR-TaxLexis-beta-v0.8/discussions
- Aplicacion de escritorio (GitHub): https://github.com/LoLR-AI/LoLR-TaxLexis-Harness/releases/latest
- Instrucciones de configuracion del modelo (ingles): https://github.com/LoLR-AI/LoLR-TaxLexis-Harness/blob/main/README.md#models
- Instrucciones de configuracion del modelo (chino): https://github.com/LoLR-AI/LoLR-TaxLexis-Harness/blob/main/README.zh.md#models
- Modelo base citado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
