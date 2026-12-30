# LexMindIA/LexMind-Privacy-4B-LoRA

## Resumen

LexMind-Privacy-4B-LoRA es un adaptador LoRA desarrollado por LexMindIA (LexMind Cursos e Treinamentos Ltda., Brasil) para la revision y de-identificacion de textos en portugues brasileño. Se monta sobre el modelo base unsloth/Qwen3.5-4B y esta orientado a la proteccion de datos personales (PII) en documentos, con un enfoque que combina mascaramiento directo de identificadores y revision contextual del riesgo de reidentificacion.

El adaptador ocupa 65 MB en disco y se distribuye en formato safetensors mediante la libreria PEFT, con licencia Apache 2.0. El autor reporta resultados sinteticos de 120/120 en el conjunto de prueba principal y 70/74 (94,59 %) en el conjunto de regresion, obtenidos con el modelo base cargado en 4 bits en Unsloth y una ventana de contexto de 2.048 tokens.

Su relevancia radica en que permite ejecutar la revision de documentos localmente (el ajuste se realizo en un GMKtec EVO-X1 Pro con GPU integrada Radeon 890M y 64 GB de RAM), sin enviar textos potencialmente sensibles a servicios externos, lo que encaja con flujos de cumplimiento de la LGPD brasileña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5, con modulos de atencion lineal |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3.5-4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (configuracion de uso indicada por el autor) |
| Tipos de cuantizacion | Base en 4 bits (QLoRA); distribuciones GGUF Q4_K_M y Q5_K_M reportadas |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF para las variantes cuantizadas |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 8 y alfa 16, con dropout 0, entrenado mediante QLoRA sobre el modelo base unsloth/Qwen3.5-4B. El ajuste abarca proyecciones del ramo de lenguaje del Qwen3.5, incluyendo modulos de atencion lineal. La configuracion se guardo con PEFT 0.18.1 y Transformers 5.3.0.

El entrenamiento consta de dos iteraciones. BR-01 partio de 200 ejemplos de siete categorias del Privacy Filter BR Dataset v8.1 de Lucian Fialho mas 700 ejemplos contextuales; un modelo Qwen4-35B-A3B ejecutado localmente genero frases usadas en 395 de esos ejemplos y LexMind definio las plantillas por reglas. BR-02 reutilizo 600 ejemplos de BR-01 y añadio 1.200 nuevos. Cada ronda uso una epoca, con tasas de aprendizaje de 0,0001 y 0,00005 y tamanio de lote efectivo de 1. En la segunda ronda, la perdida de validacion sobre 240 ejemplos distintos bajo de 0,00832727 en el paso 180 a 0,00320314 en el paso 1.800.

## Capacidades

- Mascaramiento directo de identificadores: sustituye nombres de personas, CPF, RG, PIS/PASEP, numero de matricula, correo electronico y telefono por marcadores.
- Revision contextual del riesgo de reidentificacion: evalúa a quien va dirigido el documento, con que finalidad y que registros auxiliares pueden consultar los destinatarios.
- Clasificacion de riesgo en cuatro niveles: alto (identificacion probable), medio (depende de un cruce plausible), bajo (el contexto permite descartarlo) e indeterminado (requiere mas informacion).
- Salida estructurada en JSON con campos como texto_protegido, pistas, riesgo, indireta y sensivel.
- Deteccion de identificacion indirecta mediante combinacion de pistas.
- Generacion de texto conversacional en un unico turno de usuario, sin instruccion de sistema adicional.
- Ejecucion con razonamiento desactivado (etiquetas think desactivadas en el protocolo recomendado).
- Soporte de inferencia local con el modelo base cuantizado en 4 bits.

## Casos de uso

- Revision previa a la divulgacion de expedientes en administraciones publicas: el modelo sustituye CPF, RG y datos de contacto por marcadores y devuelve una propuesta de texto_protegido que un revisor humano valida antes de compartirlo.
- Cumplimiento de la LGPD en empresas: antes de remitir documentos a terceros, se ejecuta el adaptador para clasificar el riesgo de reidentificacion y detectar combinaciones de pistas que permitan identificar a empleados.
- Gestion documental en hospitales: revision de informes con nombres de pacientes, telefonos y numeros de matricula, generando una version anonimizada para uso interno o investigacion.
- Tratamiento de documentacion academica en universidades: anonimizacion de actas y expedientes con datos de estudiantes antes de su publicacion o archivo.
- Pipeline interno de revision de correo y comunicaciones: procesamiento por lotes de documentos para detectar PII y marcar aquellos con riesgo contextual medio o alto para revision manual.
- Auditoria reproducible de anonimizacion: el adaptador se usa con temperatura 0,01 y top-k 1 para obtener salidas deterministas y comparables frente a una version de referencia, facilitando la trazabilidad.
- Prototipado en entornos sin conexion: el adaptador se ejecuta localmente sobre el base en 4 bits, sin enviar textos sensibles a APIs externas.

## Benchmarks y rendimiento

| Version | Prueba principal | Prueba de regresion | Tiempo medio en la principal |
|---|---:|---:|---:|
| BR-01 LoRA | 41/120 | 59/74 | 36,02 s |
| BR-02 LoRA | 120/120 | 70/74 | 34,25 s |
| BR-02 Q4_K_M | 116/120 | Sin evaluacion completa | 4,22 s |
| BR-02 Q5_K_M | 118/120 | 67/74 | 4,85 s |

La prueba principal consta de 90 documentos contextuales y 30 de mascaramiento directo, con 40 documentos por sector (empresas, hospitales y universidades). La de regresion reune 24 contextuales y 50 directos. Cada acierto exige cumplir todos los criterios automaticos aplicables al documento. Los resultados miden este protocolo sintetico; los conjuntos principales quedaron fuera del ajuste y se usaron para seleccionar el GGUF. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica el uso del base Qwen3.5-4B en 4 bits con Unsloth, compatible con GPU integrada Radeon 890M y 64 GB de RAM en el equipo de entrenamiento.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una GPU integrada Radeon 890M (GMKtec EVO-X1 Pro).
- Compatibilidad con GPU de consumo: el modelo base cuantizado en 4 bits esta pensado para inferencia local, segun el autor.
- Opciones de despliegue: Unsloth con PEFT 0.18.1 y Transformers 5.3.0; variantes GGUF Q4_K_M y Q5_K_M para inferencia cuantizada.
- Latencia y throughput estimados: aproximadamente 34,25 s por documento en la prueba principal con el adaptador LoRA y entre 4,22 s (Q4_K_M) y 4,85 s (Q5_K_M) con las variantes GGUF; los ensayos usaron ejecutores distintos, por lo que la comparacion no aisla el efecto de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LexMind-Privacy-4B-LoRA | Adaptador sobre Qwen3.5-4B | 2.048 tokens | 120/120 principal; 70/74 regresion (sintetico) | Apache 2.0 | Hugging Face (descargas: 0, likes: 0) |
| BR-01 LoRA (version anterior de LexMind) | Adaptador sobre Qwen3.5-4B | 2.048 tokens | 41/120 principal; 59/74 regresion | No disponible | Version previa citada por el autor |
| BR-02 Q5_K_M (GGUF del mismo ajuste) | Base Qwen3.5-4B cuantizado | No disponible | 118/120 principal; 67/74 regresion | Apache 2.0 | Distribucion GGUF referenciada por el autor |
| Modelos comparables de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El campo pistas puede repetir datos personales de forma literal; la respuesta completa y los registros de ejecucion deben protegerse igual que el documento original.
- Solo se debe revisar la propuesta de texto_protegido para un eventual compartido; la decision de difundir el documento y la evaluacion de conformidad con la LGPD dependen del contexto y de revision humana.
- Antes de reenviar una copia hay que verificar los identificadores completos, las combinaciones de pistas, los hechos, los valores y quien realizo cada accion.
- El analisis de riesgo se refiere al documento original; si el riesgo es indeterminado, indireta=false significa unicamente que la identificacion indirecta no fue confirmada.
- En la prueba de regresion, tres documentos mantuvieron pistas que debian haberse eliminado (C08, C13 y C24) y un vinculo indirecto paso desapercibido (C16).
- Los criterios de evaluacion automaticos pueden dejar pasar cambios de sentido; la evaluacion cualitativa recomienda comprobar la fidelidad de los textos que puntuan como correctos.
- Los resultados proceden de un protocolo sintetico; la generalizacion a documentos reales, textos largos, imagenes, OCR o instrucciones adversarias requiere evaluacion propia.
- El adaptador depende del modelo base unsloth/Qwen3.5-4B; el campo revision de la configuracion original es nulo, por lo que debe seleccionarse explicitamente la revision de referencia para reproducir los ensayos.
- El ambito linguistico se limita al portugues brasileño.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento normativo (LGPD) no se deriva de la licencia y exige revision humana.
- Cabecera de contexto fijada en 2.048 tokens y uso con razonamiento desactivado segun el protocolo recomendado.

## Enlaces

- [Hugging Face: LexMindIA/LexMind-Privacy-4B-LoRA](https://huggingface.co/LexMindIA/LexMind-Privacy-4B-LoRA)
- [Modelo base: unsloth/Qwen3.5-4B (revision de referencia)](https://huggingface.co/unsloth/Qwen3.5-4B/tree/3764fa359b9082ea5a1e4a5e3ac3aaf6e9671636)
- Dataset: lucianfialho/privacy-filter-br-dataset (referenciado en la model card; no se proporciona enlace directo)
