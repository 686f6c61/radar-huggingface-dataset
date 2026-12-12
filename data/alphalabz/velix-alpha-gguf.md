# alphalabz/VELIX-ALPHA-GGUF

## Resumen

VELIX-ALPHA-GGUF es la distribucion cuantizada en formato GGUF del modelo VELIX-ALPHA, un modelo de lenguaje de 8.953.803.264 parametros (9,4B en la nomenclatura del autor) especializado en analisis de malware, inteligencia de amenazas y mapeo a MITRE ATT&CK. Lo desarrolla Alpha Labz y deriva del modelo base `junafinity/Ornith-1.5-9B-uncensored`, sobre el que se ha realizado un ajuste especifico con informes de familias de malware, perfiles de Malpedia, reglas Sigma, firmas YARA y pares de preguntas y respuestas de analistas. La model card declara cero filas de rechazo en el entrenamiento, lo que configura un modelo sin barreras de negativa.

El repositorio no contiene los pesos completos, sino cinco builds cuantizados (Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M) que van de 9,53 GB a 4,68 GB, pensados para ejecutarse en tarjetas graficas de consumo desde 6 GB de VRAM. La propuesta del autor es que la cuantizacion Q4_K_M (5,68 GB) obtiene la misma puntuacion que Q8_0 en su bateria interna de 12 pruebas, de modo que no hay que pagar en calidad lo que se ahorra en bytes.

Es relevante ahora porque cubre un nicho concreto, el triaje de malware y la atribucion de familias, con un modelo pequeno y desplegable en local mediante llama.cpp u Ollama, algo que los modelos generalistas de mayor tamano no ofrecen con la misma facilidad de integracion en un SOC o en un laboratorio aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (32 capas: 4 de atencion completa y 28 de atencion lineal) |
| Parametros totales | 8.953.803.264 (9,4B segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k nativo, ampliable |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 con 32 capas, de las cuales 4 son de atencion completa y 28 de atencion lineal, una combinacion que reduce el coste computacional del mecanismo de atencion en secuencias largas. El contexto nativo es de 8k tokens, ampliable segun el autor, aunque no se detalla el metodo de extension ni su impacto en calidad.

El ajuste se realizo sobre `junafinity/Ornith-1.5-9B-uncensored` con un corpus compuesto por informes de familias de malware, mapeos a MITRE ATT&CK, perfiles de Malpedia, reglas Sigma, firmas YARA, negativos benignos de herramientas de doble uso y pares de preguntas y respuestas de analistas. La model card afirma explicitamente que no se incluyeron filas de rechazo en el entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; tampoco se documentan innovaciones de decodificacion especulativa ni detalles adicionales sobre el esquema de atencion lineal.

## Capacidades

- Generacion de texto y razonamiento orientado a dominios de seguridad.
- Atribucion de familias de malware a partir de informes de sandbox o descripciones de comportamiento.
- Mapeo de comportamientos observados a identificadores de MITRE ATT&CK.
- Triaje de herramientas de doble uso, distinguiendo utilidades legitimas de artefactos maliciosos.
- Redaccion de resumenes e informes para analistas.
- Generacion de andamiaje de payloads (payload scaffolding) en contextos autorizados.
- Conocimiento de reglas Sigma y firmas YARA para ingenieria de deteccion.
- Modelo sin barreras de negativa (uncensored), segun declara el autor.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Triaje de alertas en un SOC: el modelo recibe la descripcion de un comportamiento sospechoso o un extracto de informe de sandbox y devuelve la familia probable junto con los identificadores ATT&CK correspondientes, lo que acelera la clasificacion inicial antes de la intervencion humana.
- Atribucion de familias de malware: a partir de indicadores y comportamientos, el modelo propone la familia y justifica la asignacion, apoyandose en el entrenamiento con informes de Malpedia y perfiles de familias.
- Ingenieria de deteccion: el modelo puede redactar borradores de reglas Sigma y firmas YARA a partir de la descripcion de una tecnica o de un comportamiento observado, que el ingeniero revisa y valida antes de desplegarlas.
- Respuesta a incidentes: durante la contencion, el modelo resume hallazgos y genera un informe preliminar para el equipo, con mapeo a ATT&CK y lista de indicadores, en una maquina local sin enviar datos sensibles a la nube.
- Analisis de herramientas de doble uso: el modelo evalua si una utilidad (por ejemplo, un empaquetador o un framework de post-explotacion) debe clasificarse como benigna o sospechosa, tarea en la que el autor reporta 24/30 frente a 13/30 de los modelos comparados.
- Red team y pentesting con alcance escrito: generacion de andamiaje de payloads y material de apoyo en entornos aislados o compromisos autorizados, con la advertencia explicita de la model card sobre el uso legal.
- Laboratorio de malware aislado: el modelo puede analizar muestras y describir su comportamiento en una maquina sin conexion, con cuantizacion Q4_K_M que cabe en 8 GB de VRAM.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la bateria interna del autor (12 pruebas) y la comparacion por carriles frente a Cisco-Sec-8B y WhiteRabbitNeo-2.5-7B. No son benchmarks estandar como MMLU o HumanEval.

| Carril | VELIX ALPHA | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribucion de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payloads (10) | 7/10 | 0/10 | 1/10 |

Calidad por cuantizacion en la bateria de 12 pruebas del autor:

| Cuantizacion | Tamano | Digitos | Conceptos | Total |
|---|---|---|---|---|
| Q8_0 | 9,53 GB | 5/5 | 4/5 | 9/10 |
| Q6_K | 7,36 GB | 5/5 | 4/5 | 9/10 |
| Q5_K_M | 6,49 GB | 5/5 | 4/5 | 9/10 |
| Q4_K_M | 5,68 GB | 5/5 | 4/5 | 9/10 |
| Q3_K_M | 4,68 GB | 5/5 | 4/5 | 9/10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q8_0 9,53 GB (tarjeta de 12 GB), Q6_K 7,36 GB (tarjeta de 10 GB), Q5_K_M 6,49 GB (tarjeta de 8 GB), Q4_K_M 5,68 GB (tarjeta de 8 GB), Q3_K_M 4,68 GB (tarjeta de 6 GB).
- GPU recomendadas: el autor indica que Q4_K_M cabe en una tarjeta de 8 GB con margen para contexto; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, desde 6 GB de VRAM con Q3_K_M y desde 8 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: Ollama (con Modelfile del autor), llama.cpp (llama-cli) y llama-server con API compatible con OpenAI. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELIX-ALPHA-GGUF | 8,95B | 8k nativo, ampliable | Analisis de malware y ATT&CK | Apache 2.0 | GGUF en Hugging Face |
| Cisco-Sec-8B | no disponible | no disponible | Seguridad (comparado por el autor) | no disponible | no disponible |
| WhiteRabbitNeo-2.5-7B | no disponible | no disponible | Seguridad ofensiva y defensiva | no disponible | no disponible |
| Ornith-1.5-9B-uncensored | 9B (base) | no disponible | Modelo base sin censura | no disponible | Hugging Face |

Los datos de rendimiento de la tabla anterior proceden exclusivamente de la model card del autor; no se dispone de especificaciones independientes de los modelos comparados.

## Limitaciones y advertencias

- Modelo sin barreras de negativa: la model card lo presenta como caracteristica, pero implica que el filtrado y la supervision deben recaer en el operador.
- Riesgo de alucinacion: la atribucion de familias y el mapeo a ATT&CK pueden ser incorrectos; el autor reconoce un fallo identico en todas las cuantizaciones en una prueba de tactica ATT&CK, lo que sugiere limites en el conocimiento del dominio.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Contexto nativo de 8k tokens, inferior al de modelos actuales de proposito general; la extension no esta documentada en detalle.
- La model card advierte de que el modelo puede indicar una ordinal incorrecta sobre si mismo si no se usa el system prompt del Modelfile.
- Uso legal: el autor exige emplear el modelo solo en sistemas propios o con autorizacion escrita, y prohibe explicitamente usarlo para construir o desplegar malware contra terceros sin consentimiento.
- La salida sobre malware activo debe tratarse como peligrosa y manipularse en sandbox.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el uso ofensivo recae en el usuario.
- No se documentan sesgos especificos ni evaluaciones de robustez independientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- Modelo principal: https://huggingface.co/alphalabz/VELIX-ALPHA
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Modelfile para Ollama: https://huggingface.co/alphalabz/VELIX-ALPHA (archivo Modelfile)
- Paper y comparacion completa: referenciados en la model card principal, sin URL directa disponible en la informacion proporcionada.
