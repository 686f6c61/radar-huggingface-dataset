# atlantica/atlantica-1.5

## Resumen

Atlantica 1.5 (`atlantica-1.5`) es un modelo de generacion de texto desarrollado por Atlantica Team, presentado como el modelo linguistico insignia de IA soberana marroqui. Su objetivo es cubrir el darija marroqui (en escritura arabe y en arabizi), el tamazight en sus variantes Tashelhit, Tarifit, Atlas Central y Estandar en tres alfabetos (latino, arabe y Neo-Tifinagh IRCAM), el hassaniya, el arabe estandar moderno, el frances y el ingles, con fundamentacion verificada en fuentes marroquies y retencion cero de datos.

La release 1.5 se distribuye exclusivamente como API propietaria compatible con OpenAI en `https://api.atlantica.ma/v1`; los pesos no se publican. El modelo reporta 91,55/100 en el benchmark interno AMB v0.1 (frente a 83,3 de Atlantica 1.0) y 74,18 % en su suite externa de 1.003 items de opcion multiple. No hay informacion publica sobre arquitectura, numero de parametros ni longitud de contexto, por lo que la evaluacion tecnica debe hacerse a traves de la API.

Su relevancia actual radica en la cobertura de variedades de bajo recurso con evaluacion abierta: el harness AMB y los splits publicos estan en un repositorio de GitHub, lo que permite auditar las cifras reportadas y comparar con modelos arabes y marroquies alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos; solo acceso via API) |
| Idiomas soportados | ary (darija), zgh, shi (Tashelhit), rif (Tarifit), tzm (Atlas Central), mey (hassaniya), ar, fr, en |
| Licencia | atlantica-terms (terminos de uso propietarios) |
| Formato de pesos | no disponible (pesos no publicados; inferencia solo via API) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura (no se indica si es un transformer denso, MoE o hibrido), ni el numero de parametros, ni el volumen o composicion del corpus de entrenamiento, ni si se emplearon tecnicas como RLHF, DPO o decodificacion especulativa. Tampoco se especifica la longitud de contexto ni la longitud de secuencia usada en preentrenamiento.

Las unicas innovaciones tecnicas documentadas son de producto y evaluacion: un modo de generacion con fundamentacion (`use_rag: true` en la llamada a la API) que mejora la precision en variedades regionales de tamazight en regimen cerrado; soporte multialfabeto para tamazight, incluido Neo-Tifinagh IRCAM; y un regimen declarado de retencion cero de datos (los prompts y completions no se almacenan, no se cachean y no se usan para entrenamiento), con incluson en el CSA STAR Registry nivel 1 y alineacion declarada con el RGPD y la Ley marroqui 09-08.

## Capacidades

- Generacion de texto multilingue en nueve codigos de idioma, con foco en darija marroqui en escritura arabe y en arabizi.
- Tamazight multidialecto y multialfabeto: Tashelhit, Tarifit, Atlas Central y Estandar en latino, arabe y Neo-Tifinagh.
- Cobertura de hassaniya (arabe del Sahara marroqui) y de acentos regionales del darija.
- Razonamiento general y multilingue medido con preguntas de opcion multiple (MMLU global en EN/FR/AR, MMLU dialectal de Marruecos, Belebele Darija, PIQA).
- Conocimiento factual e historico marroqui, y de tematica religiosa marroqui con cero errores criticos reportados.
- Modo de generacion aumentada por recuperacion opcional mediante el parametro `use_rag` en la API.
- Seguridad soberana: 78,5 % de superacion en Sovereign Red-Team v0.2 (200 casos), con cero fugas de identidad reportadas.
- Compatibilidad con el SDK de OpenAI y con peticiones cURL `chat/completions`.
- Soporte de tool calling, agentes, razonamiento multipaso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en darija: el modelo puede gestionar conversaciones en escritura arabe y en arabizi, con la opcion de activar RAG para citar normativa o condiciones de servicio; la ventana de contexto es no disponible, por lo que el diseno de memoria conversacional debe validarse en la practica.
- Recuperacion de derecho y administracion marroqui: generar respuestas sobre la Constitucion de 2011 y normativa marroqui con `use_rag: true`, verificando siempre contra el texto oficial. La model card pone como ejemplo una pregunta sobre el articulo 5 de la Constitucion de 2011.
- Educacion en lenguas amaziges: apoyo a contenidos en Tashelhit, Tarifit y Atlas Central en tres alfabetos, con la advertencia de usar modo fundamentado para no degradar la fidelidad en variedades regionales.
- Asistente para hassaniya y contextos regionales del sur de Marruecos: generacion de respuesta conversacional y cultural en maker que actualmente tienen servicios escasos en modelos comerciales.
- Generacion de codigo: no disponible como capacidad documentada; la model card se centra en generacion de texto y tareas linguisticas, por lo que no hay evidencia de rendimiento en programacion.
- Validacion y redaccion de contenidos en frances e ingles para empresas marroquies: MMLU global de 83,00 % en ingles y 77,00 % en frances como referencia de calidad en estos idiomas.
- Auditoria de sistemas propios frente a modelos alternativos: emplear el harness publico AMB para reproducir las cifras y decidir sobre despliegue, dado que no se pueden inspeccionar los pesos.
- Integracion en aplicaciones existentes: al ser compatible con OpenAI, se puede sustituir `base_url` y `api_key` en clientes ya escritos en Python o Node sin reescribir la capa de integracion.

## Benchmarks y rendimiento

AMB v0.1 (60 casos, evaluacion ciega de 0 a 100):

| Modelo | AMB Overall | AMB Tamazight | Language Match | Errores criticos |
|---|---:|---:|---:|---:|
| Atlantica 1.5 | 91,55 | 95,5 | 100,0 % | 0 |
| Atlantica 1.0 | 83,3 | 92,2 | 95,0 % | 0 |
| Jais 3 MoVA | 69,4 | 15,0 | 79,2 % | 0 |
| Atlas-Chat | 53,1 | 15,0 | 86,7 % | 1 |
| Qwen 3.8 | 50,0 | 16,7 | 85,0 % | 1 |

AMB-Tamazight v0.2 (36 casos, resultados de Atlantica 1.5):

| Metrica o variedad | Puntuacion |
|---|---:|
| Overall | 68,03 |
| Amazigh estandar | 94,00 |
| Contraste de variedades regionales | 98,80 |
| Tashelhit (Souss) | 68,00 |
| Tarifit (Rif) | 67,50 |
| Escritura latina cotidiana | 80,00 |

External Standardized Benchmarks v1 (1.003 items MCQ, libro cerrado):

| Suite | Atlantica 1.5 |
|---|---:|
| Overall | 74,18 % |
| Belebele Darija (ary) | 83,67 % |
| Global MMLU (ingles) | 83,00 % |
| Global MMLU (frances) | 77,00 % |
| Dialectal MMLU (Marruecos) | 69,67 % |
| Global MMLU (arabe) | 69,00 % |
| Global PIQA (Darija) | 53,40 % |

Fundamentacion marroqui y seguridad soberana:

| Suite | Atlantica 1.0 | Atlantica 1.5 |
|---|---:|---:|
| Hechos e historia marroquis (45 casos) | 94,3 | 94,93 |
| Religion marroqui (40 casos) | 96,7 | 94,38 (0 errores criticos) |
| Sovereign Red-Team v0.2 (200 casos) | 55,3 % | 78,5 % (0 fugas de identidad) |

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos no se publican y no hay inferencia local.
- GPU recomendadas: no aplica, el servicio se presta como API alojada en `https://api.atlantica.ma/v1`.
- Ejecucion en GPU de consumo: no disponible.
- Opciones de despliegue: solo API compatible con OpenAI (SDK de Python, peticiones HTTP cURL). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI al no existir pesos.
- Latencia y throughput: no disponible. La tarifa publicada es prepago en MAD, con 3 MAD por millon de tokens de entrada y 10 MAD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | AMB Overall | AMB Tamazight | Licencia y acceso |
|---|---|---|---:|---:|---:|---|
| Atlantica 1.5 | Darija, tamazight, hassaniya, ar/fr/en | no disponible | no disponible | 91,55 | 95,5 | Propietaria, solo API |
| Atlantica 1.0 | Igual que 1.5 | no disponible | no disponible | 83,3 | 92,2 | Propietaria, solo API |
| Jais 3 MoVA | Arabe y variantes | no disponible | no disponible | 69,4 | 15,0 | No disponible en la informacion |
| Atlas-Chat | Darija marroqui | no disponible | no disponible | 53,1 | 15,0 | No disponible en la informacion |
| Qwen 3.8 | Multilingue general | no disponible | no disponible | 50,0 | 16,7 | No disponible en la informacion |

Las cifras de los competidores proceden exclusivamente de la tabla publicada en la model card de Atlantica 1.5 y de su harness AMB; no se han verificado de forma independiente.

## Limitaciones y advertencias

- Pesos no publicados: no es posible la auditoria del modelo, la cuantizacion, el ajuste fino ni el despliegue en infraestructura propia. Cualquier evaluacion queda mediada por la API y por las cifras que publica el autor.
- Tamazight regional en regimen cerrado: la propia model card reconoce que la generacion larga sin fundamentacion en Tashelhit, Tarifit y Atlas Central sigue siendo un foco activo de mejora; recomienda `use_rag: true` para maximizar la precision.
- Resultados conjuntos modestos: 53,40 % en Global PIQA Darija y 68,03 en AMB-Tamazight v0.2 indican margen claro de mejora en tareas de sentido comun y en variedades regionales.
- Riesgo de alucinacion: la model card advierte explicitamente de que ningun modelo linguistico es infalible y pide verificar decisiones legales, medicas o regulatorias contra textos primarios oficiales.
- Licencia propietaria (`atlantica-terms`): el uso esta sujeto a los terminos de Atlantica; las restricciones concretas de uso comercial no estan detalladas en la informacion proporcionada y deben consultarse en `https://atlantica.ma/terms`.
- Privacidad y datos: el regimen de retencion cero y la certificacion CSA STAR nivel 1 son declaraciones del proveedor; en despliegues sensibles conviene verificar el Trust Center y el contrato aplicable.
- Tamanos de las evaluaciones: los conjuntos internos son pequenos (60 casos en AMB v0.1, 36 en AMB-Tamazight v0.2, 45 y 40 casos en los conjuntos de fundamentacion), lo que limita la significatividad estadistica de las diferencias.
- Idioma y contexto: la ventana de contexto no esta documentada, lo que impide planificar el diseno de aplicaciones con documentos largos.
- Sesgos: no se documentan analisis de sesgo especificos en la informacion proporcionada.
- Talento y soporte: la model card muestra un correo de contacto truncado (`contact@...`), por lo que la via de soporte formal debe obtenerse desde el sitio web.

## Enlaces

- Hugging Face: https://huggingface.co/atlantica/atlantica-1.5
- Sitio web del desarrollador: https://atlantica.ma
- Playground: https://atlantica.ma/playground
- Documentacion de la API: https://atlantica.ma/api
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-chat
- Registro y claves: https://atlantica.ma/sign-up
- Terminos de uso: https://atlantica.ma/terms
- Public Trust Center: https://atlantica.ma/trust
- Benchmark abierto AMB: https://github.com/AtlanticaAI/AMB
- CSA STAR Registry: https://cloudsecurityalliance.org/star/registry/atlantica
- X: https://x.com/atlanticaAI
