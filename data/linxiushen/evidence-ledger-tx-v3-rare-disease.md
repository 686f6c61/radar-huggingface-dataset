# Linxiushen/evidence-ledger-tx-v3-rare-disease

## Resumen
Evidence-Ledger-Tx v3.0 es un sistema especializado en enfermedades raras orientado a evaluar la accionabilidad terapeutica de variantes geneticas mediante edicion genica (CRISPR base editing y prime editing). Lo desarrolla Xulin Chen (Linxiushen), vinculado a la Xi'an Jiaotong University / AIDD Open Lab, y se presenta como candidato al desafio SAIL Therapeutic Actionability AI Challenge (tier 1, pesos abiertos de hasta 32B) respaldado por Harvard Medical School, Stanford, NEJM AI y Hugging Face.

El sistema combina un modelo de razonamiento local Qwen3-14B en cuantizacion de 4 bits con un libro de evidencias verificado de 136 entradas neurogeneticas, que citan 56 URL de OMIM, ClinVar, UniProt, PubMed y ClinicalTrials.gov repartidas en cuatro trastornos raros. Su propuesta central es reducir las alucinaciones mediante reglas biologicas deterministas: comprobacion de longitud proteica y dominios funcionales en UniProt, reglas de quimica de transicion de bases para ABE/CBE/prime editing y limites de carga de un vector AAV9 (hasta 4,7 kb).

Es relevante ahora porque aplica un enfoque verificable ("evidence ledger") a un dominio donde los errores tienen consecuencias reales, combinando un modelo abierto de 14B con un corpus cerrado auditable. La publicacion es muy reciente (29 de diciembre de 2026), con 0 descargas y 0 likes, y el autor no ha publicado resultados de benchmarks ni datos de evaluacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-14B (transformer) con capa de recuperacion determinista sobre un libro de evidencias; arquitectura detallada no disponible |
| Parametros totales | 14B (modelo base Qwen3-14B, segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (modelo base); el sistema se distribuye como repositorio y no se especifican pesos cuantizados adicionales |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se listan archivos safetensors ni GGUF en la informacion) |

## Arquitectura y entrenamiento
El sistema se apoya en un modelo de razonamiento Qwen3-14B en 4 bits, que actua como motor de inferencia, rodeado de componentes deterministas que actuan como barrera frente a la alucinacion. Esos componentes verifican la longitud exacta de la proteina y los dominios funcionales en UniProt, aplican reglas quimicas de transicion de bases para editores de adenina (ABE), citosina (CBE) y prime editing, y comprueban que el vector unico AAV9 no supere 4,7 kb de carga. La model card declara 136 entradas de evidencia y 56 URL citadas de OMIM, ClinVar, UniProt, PubMed y ClinicalTrials.gov distribuidas en cuatro enfermedades raras, con cero URL alucinadas en su verificacion.

No se proporciona informacion sobre el procedimiento de entrenamiento o ajuste (numero de tokens, composicion del dataset, etapas de RLHF o DPO), ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. Tampoco se detalla si el libro de evidencias se utiliza mediante recuperacion en tiempo de inferencia o si forma parte de un ajuste fino.

## Capacidades
- Razonamiento biomedico sobre variantes geneticas en enfermedades raras neurogeneticas.
- Verificacion determinista de anotaciones UniProt: longitud de secuencia y dominios funcionales.
- Evaluacion de estrategias de edicion genica: ABE, CBE y prime editing segun reglas de transicion de bases.
- Comprobacion de restricciones de empaquetado en AAV9 (limite de 4,7 kb por vector).
- Generacion de referencias verificadas a OMIM, ClinVar, UniProt, PubMed y ClinicalTrials.gov, con el objetivo de evitar URL no existentes.
- Capacidad de razonamiento tipo cadena de pensamiento heredada de Qwen3 (la model card no detalla el uso de modo thinking ni de etiquetas think).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion.

## Casos de uso
- Priorizacion de variantes para un comite clinico: el sistema recupera la entrada correspondiente del libro de evidencias, comprueba longitud y dominios de la proteina en UniProt y devuelve una recomendacion de terapia con citas verificables, lo que permite a un equipo de genetica revisar la propuesta sin riesgo de referencias inventadas.
- Seleccion de modalidad de edicion genica: dadas las caracteristicas de la variante, el sistema aplica las reglas deterministas de transicion de bases para descartar ABE o CBE cuando la sustitucion no es compatible y proponer prime editing si procede.
- Revision de viabilidad de terapia AAV9: el sistema calcula si la carga de transgen mas elementos regulatorios cabe en los 4,7 kb del vector unico y alerta cuando se requiere una estrategia de doble vector.
- Auditoria documental de propuestas terapeuticas: gracias a las 56 URL citadas de OMIM, ClinVar, UniProt, PubMed y ClinicalTrials.gov, un investigador puede comprobar de forma trazable cada afirmacion de un informe.
- Exploracion preliminar de ensayos clinicos relevantes: las referencias a ClinicalTrials.gov permiten enlazar rapidamente un caso con los estudios activos registrados para esa enfermedad.
- Docencia y formacion en edicion genica: el enfoque de libro de evidencias cerrado y verificable lo hace util como material para explicar el proceso de evaluacion de accionabilidad terapeutica en cuatro trastornos raros concretos.
- Integracion en flujos de trabajo de AI4Science: al ser un repositorio con licencia Apache-2.0, puede incorporarse a pipelines internos de laboratorios que necesiten un componente de verificacion con citas auditables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El modelo base Qwen3-14B en 4 bits requiere aproximadamente 8-10 GB de VRAM solo para pesos, sin contar el contexto ni los componentes de recuperacion; los requisitos exactos del sistema no estan especificados en la model card.
- GPU recomendadas: no disponible; por tamano, encaja en tarjetas consumer como RTX 4090 o RTX 4080 en cuantizacion de 4 bits, y es holgado en A100 o H100.
- No se indican opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han identificado modelos comparables en la informacion proporcionada. El sistema no es un modelo de proposito general sino una combinacion de Qwen3-14B con un libro de evidencias cerrado, por lo que una comparativa estricta con otros modelos de 14B obligaria a datos de evaluacion que no se han publicado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de resultados |
|---|---|---|---|---|
| Evidence-Ledger-Tx v3.0 | 14B (base Qwen3-14B en 4 bits) | no disponible | Apache-2.0 | Sin benchmarks publicados |
| Qwen3-14B | 14B | no disponible en esta informacion | Apache-2.0 (segun la model card del sistema) | No detallados aqui |
| Alternativas biomedicas especializadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Cobertura muy reducida: el libro de evidencias solo cubre cuatro enfermedades raras neurogeneticas y 136 entradas, por lo que fuera de ese ambito el sistema no ofrece las garantias de verificacion que promete.
- No se han publicado benchmarks, evaluaciones clinicas ni validaciones independientes; las afirmaciones de "cero alucinaciones" son del autor y no estan contrastadas.
- Riesgo de alucinacion residual: aunque las URL son verificadas, el modelo de razonamiento Qwen3-14B puede generar inferencias incorrectas sobre la evidencia recuperada si no se supervisa.
- No es un dispositivo medico ni sustituye el juicio clinico; cualquier recomendacion terapeutica debe revisarse por profesionales.
- El repositorio tiene 0 descargas y 0 likes y se publico el 29 de diciembre de 2026, sin historial de mantenimiento ni comunidad que lo respalde.
- Los idiomas soportados no estan declarados; no se garantiza el rendimiento en castellano.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluacion hace desaconsejable su uso en produccion sanitaria.
- La model card incluye datos de contacto personal del autor (telefono y correo) sin que se indique un canal de soporte tecnico formal.

## Enlaces
- Hugging Face: https://huggingface.co/Linxiushen/evidence-ledger-tx-v3-rare-disease
- Repositorio GitHub (release v3.0.0): https://github.com/Linxiushen/evidence-ledger-tx/releases/tag/v3.0.0
