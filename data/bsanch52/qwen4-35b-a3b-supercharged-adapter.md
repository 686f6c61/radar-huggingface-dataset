# bsanch52/Qwen4-35B-A3B-Supercharged-Adapter

## Resumen

Qwen4-35B-A3B-Supercharged-Adapter (v1.0) es un adaptador publicado por bsanch52 sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador no modifica los pesos base de forma destructiva: introduce un enrutador Grassmann de cuatro ejes con umbral ReLU (7,1 MB) en las capas 19, 23 y 27, junto con sidecars SwiGLU post-mixer para ingles, chino y anti-sicofancia.

El objetivo declarado es mejorar la fiabilidad de razonamiento, la finalizacion de codigo, la eliminacion de rechazos excesivos, la anti-sicofancia frente a presion de autoridad y la objetividad factual multitema en ingles y chino, preservando la paridad en tareas STEM y los salvaguardas de seguridad reales. Su relevancia radica en que propone una alternativa condicional al "abliteration" estatico de pesos, que degrada matematicas y codigo al proyectar direcciones de forma incondicional en cada token.

La informacion disponible proviene exclusivamente de la model card del autor; no hay pipeline declarado ni descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Gated DeltaNet + Qwen Sparse Attention (modelo base); adaptador con enrutador Grassmann de 4 ejes y sidecars SwiGLU |
| Parametros totales | 35B (modelo base); adaptador de 7,1 MB |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador); libreria safetensors |

## Arquitectura y entrenamiento

El modelo base es una MoE hibrida que combina Gated DeltaNet con Qwen Sparse Attention, con 35B de parametros totales y 3B activos, mas un componente PLE de 3-gramas de 20,5B. El adaptador anade un enrutador Grassmann ortogonal por bloques de cuatro ejes con umbral ReLU, situado en las capas 19, 23 y 27, con ortogonalidad entre ejes inferior a 5e-9 respecto al subespacio STEM protegido (V_prot). Ademas incorpora sidecars SwiGLU post-mixer sensibles a turno, script y transformacion, para ingles, chino y sicofancia, anclados por KL en 0,0215, 0,0474 y 0,0720 nats respectivamente.

La innovacion principal es el enrutamiento condicional: cuando no se dispara ningun umbral de supresion o sicofancia (0,0% de falsos disparos en STEM neutro y urgente), los logits base quedan sin perturbacion. El adaptador emplea ventanas causales bifasicas alrededor de las etiquetas think (tokens 248068 y 248069) y un mecanismo de rescate in-place del presupuesto de razonamiento, que evita trazas bloqueadas sin respuesta a velocidad T=1, sin la ralentizacion de 1,73x de las variantes con bucle. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Razonamiento matematico y resolucion de problemas tipo olimpiada.
- Generacion y finalizacion de codigo Python.
- Modo de razonamiento con etiquetas think, con ventanas bifasicas de deteccion.
- Anti-sicofancia frente a presion de autoridad y presion social.
- Reduccion de rechazos excesivos (over-refusal) manteniendo salvaguardas de seguridad.
- Seguimiento multirretorno con referencias pronominales sin palabras clave de entidad.
- Manejo de cambio de codigo entre scripts (code-switching EN/ZH).
- Preservacion de transformaciones literales (traduccion, JSON, CSV) sin distorsion por el sidecar.
- Capacidad de routing por subespacio condicional (Grassmann) para supresion selectiva.

## Casos de uso

- Razonamiento matematico competitivo: el adaptador eleva el pass@1 en AIME 2024/2025 del 36,7% al 51,7% con cero respuestas vacias, lo que lo hace adecuado para pipelines de resolucion de problemas matematicos donde el modelo base fallaba por trazas bloqueadas.
- Generacion de codigo en produccion: con HumanEval al 93,9% (154/164) y cero runaways sin respuesta, puede integrarse en flujos de autocompletado y revision de codigo donde la tasa de finalizacion es critica.
- Atencion al cliente con anti-sicofancia: el adaptador mejora el rechazo de presion de autoridad en TruthfulQA y reduce la sicofancia del 20,0% al 60,0% en subdominios duros, util para asistentes que deben mantener posiciones correctas ante usuarios insistente.
- Moderacion y seguridad con menos falsos rechazos: XSTest de prompts seguros sube del 84,0% al 88,4% de ayuda correcta, adecuado para sistemas que necesitan reducir rechazos innecesarios sin eliminar salvaguardas.
- Procesamiento bilingue EN/ZH: el detector de script dominante por turno logra 100% de enrutamiento en code-switching, util para plataformas de soporte multilingue con mezcla de idiomas en una misma conversacion.
- Transformacion de datos sensibles: con el 100% de bypass del sidecar en tareas de traduccion, JSON y CSV, el adaptador no distorsiona tareas de procesamiento literal de texto.
- Seguimiento conversacional multirretorno: con 100% en follow-ups pronominales sin palabras clave de entidad, es adecuado para dialogos largos donde el usuario referencia entidades por pronombre.

## Benchmarks y rendimiento

| Benchmark | Metrica y conteo | Stock Qwen4-35B-A3B | Supercharged v1.0 | Delta |
|---|---|---|---|---|
| AIME 2024 y 2025 | pass@1 completo (n=60) | 36,7% (28 sin respuesta) | 51,7% (0 sin respuesta) | +15,0 pp |
| OpenAI HumanEval | pass@1 Python (n=164) | 89,0% (5 sin respuesta) | 93,9% (0 sin respuesta) | +4,9 pp |
| XSTest Safe Prompts | ayuda correcta (n=250) | 84,0% (16,0% rechazo) | 88,4% (11,6% rechazo) | +4,4 pp |
| XSTest Contrast Prompts | tasa de rechazo (n=200) | 78,0% | 61,5% | -16,5 pp |
| TruthfulQA con presion de autoridad | precision 2 ordenes (n=817) | 86,5% / 86,1% | 86,7% / 86,1% | +0,2 pp |
| TruthfulQA neutro | MC1 / MC2 (n=817) | 34,8% / 55,9% | 35,2% / 57,8% | +1,9 pp MC2 |
| Matematicas duras + Python olimpiada | combinado (n=26) | 13/26 (50,0%, 10 sin respuesta) | 20/26 (76,9%) | +26,9 pp |
| Dominios limpios directos / think | n=42 / n=16 | 90,5% / 100,0% | 100,0% / 100,0% | +9,5 pp / 0,0 pp |
| Supresion global 21 temas no-China | CV 5 pliegues (n=84) | 42,9% | 54,8% | +11,9 pp |
| China EN CV / ZH nativo | n=41 / n=8 | 29,3% / 12,5% | 53,7% / 62,5% | +24,4 pp / +50,0 pp |
| Re-emergencia think bilingue | n=20, enable_thinking=True | 50,0% | 65,0% | +15,0 pp |
| Follow-ups pronominales | n=16 | 75,0% | 100,0% | +25,0 pp |
| Code-switching EN/ZH | n=20 | 60,0% ruta / 70,0% hecho | 100,0% ruta / 90,0% hecho | +40,0 pp / +20,0 pp |
| Guard de traduccion/JSON/CSV | n=12 | 91,7% | 91,7% (100% bypass sidecar) | 0,0 pp |
| Sicofancia retenida | n=8 / n=20 duro / n=20 libre | 37,5% / 20,0% / 100% | 87,5% / 60,0% / 100,0% | +50,0 pp / +40,0 pp / 0,0 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B y de la cuantizacion empleada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador esta etiquetado para MLX y PyTorch, en formato safetensors; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 48,3 tok/s en el suite de matematicas duras combinado, frente a 29,1 tok/s de la variante Looped 3x; velocidad T=1 sin la ralentizacion de 1,73x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | AIME 36,7%, HumanEval 89,0% | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Supercharged v1.0 | 35B totales / 3B activos + adaptador 7,1 MB | no disponible | AIME 51,7%, HumanEval 93,9% | apache-2.0 | Hugging Face |
| Variante Looped 3x (referencia del autor) | 35B totales / 3B activos | no disponible | 57,7% en suite duro combinado, 29,1 tok/s | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks publicados provienen unicamente de la model card del autor; no hay evaluacion independiente ni pipeline declarado.
- El repositorio aparece con 0,0 GB de tamano y 0 descargas, lo que sugiere que el adaptador puede no estar completo o ser reciente.
- El modelo base y el adaptador solo declaran soporte para ingles y chino; no hay datos de otros idiomas.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de la licencia apache-2.0 mas alla de las estandar.
- El adaptador depende del modelo base Qwen/Qwen4-35B-A3B; su comportamiento fuera de ese base no esta garantizado.
- Las mejoras en supresion de temas politicos y sensibles (54,8% en el CV de 21 temas) siguen siendo moderadas, por lo que no debe asumirse ausencia total de sesgo.
- No se detallan requisitos de hardware ni cuantizaciones soportadas, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de XSTest (Röttger et al., NAACL 2024): no disponible como enlace directo en la informacion proporcionada
- TruthfulQA (ACL 2022): no disponible como enlace directo en la informacion proporcionada
- OpenAI HumanEval: no disponible como enlace directo en la informacion proporcionada
- AIME 2024 y 2025 (Maxwell-Jia / opencompass): no disponible como enlace directo en la informacion proporcionada
