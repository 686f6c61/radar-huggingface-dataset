# mradermacher/Forgotten-Abomination-70B-v5.0-GGUF

## Resumen

Forgotten-Abomination-70B-v5.0-GGUF es la versión cuantizada en formato GGUF del modelo base ReadyArt/Forgotten-Abomination-70B-v5.0, un ajuste fino de 70.553.706.560 parámetros (aproximadamente 70,6 mil millones) orientado a generación conversacional sin alineación de seguridad, roleplay de contenido explícito (ERP) y temáticas NSFW. La cuantización la mantiene mradermacher, que publica versiones estáticas Q2_K hasta Q8_0. El modelo está etiquetado explícitamente como «unaligned», «dangerous» y «nsfw», lo que indica que sus salvaguardas de contenido han sido eliminadas o no se aplicaron en el ajuste.

La relevancia de esta ficha es fundamentalmente técnica y evaluativa: permite a desarrolladores e investigadores valorar el coste de ejecutar un modelo denso de 70B en cuantizaciones GGUF que van de 26,5 GB (Q2_K) a 75,1 GB (Q8_0), y decidir si encaja en hardware consumer o de servidor. La licencia declarada es llama3.3, lo que arrastra las restricciones de la licencia de Llama 3.3. El repo ocupa 481,3 GB por la acumulación de múltiples cuantizaciones y particiones.

La model card es mínima: no documenta arquitectura, datos de entrenamiento, longitud de contexto ni benchmarks. Todos esos campos se marcan como «no disponible» en esta ficha. El uso legítimo queda restringido a investigación de alineación, red-teaming y evaluación de riesgos, no a despliegues comerciales de cara al público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 70.553.706.560 (unos 70,6 mil millones) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); versiones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (modelo base en otro formato, no especificado en la card) |
| Tamano del repo | 481,3 GB |
| Descargas | 405 |
| Likes | 1 |

## Arquitectura y entrenamiento

No hay información publicada en la model card sobre la arquitectura del modelo base: no se especifica si es un transformer denso, Mixtral-style MoE ni el tipo de atención. El número de parámetros (70.553.706.560) sugiere una arquitectura densa de la familia Llama 3.x de 70B, consistente con la licencia llama3.3 declarada, pero la card no lo confirma.

Tampoco se documentan los datos de entrenamiento (tokens, composición del dataset, procesos de RLHF/DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card únicamente indica que se trata de cuantizaciones estáticas del modelo ReadyArt/Forgotten-Abomination-70B-v5.0, con una versión adicional de cuantizaciones ponderadas/imatrix en mradermacher/Forgotten-Abomination-70B-v5.0-i1-GGUF. Las cuantizaciones se generan sin calibración imatrix en el repo principal (sí en el repo i1-GGUF).

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno y roleplay.
- Contenido explícito y ERP (erotic roleplay) sin filtros de alineación, según las etiquetas «nsfw», «explicit», «erp».
- Modo «unaligned»: no aplica rechazos de seguridad habituales, lo que lo hace útil solo para evaluación de riesgos.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), pensado para inferencia GGUF vía llama.cpp y derivados.
- Multilingüe: no disponible; la card solo declara inglés.
- Tool calling, function calling, razonamiento matemático, visión, audio: no disponibles o no declaradas.

## Casos de uso

- Investigación de alineación y red-teaming: este modelo permite estudiar cómo responde un 70B sin salvaguardas a prompts adversarios, comparando sus salidas con versiones alineadas para medir el efecto del ajuste.
- Evaluación de seguridad de pipelines: un equipo puede integrarlo en un arnés de pruebas para comprobar si sus filtros de entrada/salida detectan contenido explícito o potencialmente dañino antes de desplegar modelos comerciales.
- Pruebas de carga de cuantizaciones GGUF: permite medir el throughput y la calidad (perplejidad) de Q2_K frente a Q4_K_M o Q8_0 en un modelo de 70B, informando decisiones de cuantización para despliegues propios.
- Investigación de degradación por cuantización: al ofrecer 11 variantes desde 26,5 GB a 75,1 GB, sirve para estudiar cómo cae la calidad en cuantizaciones agresivas (Q2_K, Q3_K_S) frente a recomendadas (Q4_K_M, Q6_K).
- Experimentos de roleplay creativo controlado en entornos cerrados: solo en entornos de investigación con usuarios informados, dado el etiquetado NSFW/explicit y la ausencia de filtros.
- Benchmarks internos de infraestructura: ejecutar un 70B con llama.cpp en GPUs de 48-80 GB (A100, H100, RTX A6000) para calibrar latencia y VRAM en cuantizaciones de 38-75 GB antes de invertir en infraestructura.
- Estudio de sesgos en modelos no alineados: analizar la distribución de respuestas sobre temas sensibles para caracterizar sesgos emergentes en modelos sin RLHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Ni la model card de la cuantización ni la del modelo base citada aportan MMLU, HumanEval, GSM8K ni perplejidades medidas. La card menciona un gráfico externo (quantpplgraph.png) que compara tipos de cuantización de forma genérica, no resultados específicos de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 26,5 GB (Q2_K) hasta 75,1 GB (Q8_0), más overhead de contexto KV cache; Q4_K_M ronda 42,6 GB y Q6_K 58,0 GB.
- GPU recomendadas por cuantización: Q4_K_M o Q6_K en A100 80GB, H100 80GB o 2×RTX A6000 48GB; Q8_0 requiere 80 GB y partición en dos ficheros (part1of2/part2of2).
- ¿Cabe en consumer GPU? Q2_K (26,5 GB) y Q3_K_S (31 GB) caben en una RTX 4090 de 24 GB solo con offload parcial a CPU/VRAM compartida; Q4_K_S (40,4 GB) y superiores no caben en una sola consumer GPU de 24 GB; requieren 2×RTX 4090 (48 GB) o similar.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF), TGI (soporte GGUF limitado); la card recomienda consultar los README de TheBloke para concatenar ficheros Q6_K y Q8_0 partidos.
- Latencia y throughput: no disponibles; dependen de la GPU y de la cuantización elegida.
- Para cuantizaciones imatrix/ponderadas de mayor calidad: usar mradermacher/Forgotten-Abomination-70B-v5.0-i1-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Forgotten-Abomination-70B-v5.0-GGUF (este) | 70,6B | no disponible | llama3.3 | GGUF | Unaligned, NSFW/ERP, en |
| Forgotten-Abomination-70B-v5.0 (base) | 70,6B | no disponible | llama3.3 | no disponible | Versión sin cuantizar de ReadyArt |
| Forgotten-Abomination-70B-v5.0-i1-GGUF | 70,6B | no disponible | llama3.3 | GGUF imatrix | Misma base, cuantizaciones ponderadas de mayor calidad |
| Llama 3.3 70B Instruct (referencia por licencia) | 70,6B | no disponible en la ficha | llama3.3 | safetensors/GGUF | Modelo alineado; solo se cita como referencia de familia |

La comparación con Llama 3.3 70B es solo indicativa: la licencia declarada (llama3.3) sugiere que el base desciende de esa familia, pero la model card no lo confirma ni ofrece datos de rendimiento comparables. No hay información sobre modelos comparables en eficiencia o calidad publicados por el autor.

## Limitaciones y advertencias

- Contenido explícito y NSFW: la card lo etiqueta como nsfw, explicit, erp y not-for-all-audiences; no es apto para uso público general ni entornos sin control de acceso.
- Modelo «unaligned» y «dangerous»: sus salvaguardas de seguridad están eliminadas o ausentes; puede producir contenido dañino, ilegal o inapropiado, y no debe desplegarse en producción con usuarios externos.
- Riesgo de alucinación: no se ha evaluado ni publicado; al ser un ajuste sin benchmarks, la fiabilidad factual es desconocida.
- Idioma: solo inglés; uso en otros idiomas no está soportado ni evaluado.
- Licencia llama3.3: arrastra las obligaciones de la licencia de Llama 3.3 (atribución, política de uso aceptable, restricciones para empresas >700M de usuarios mensuales). El uso comercial con la textura de un modelo unaligned/NSFW puede incumplir la política de uso aceptable de dicha licencia y queda bajo responsabilidad del usuario.
- Calidad por cuantización: las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; la propia card marca Q3_K_M como «lower quality» y recomienda Q4_K_S, Q4_K_M, Q6_K y Q8_0.
- Particiones: Q6_K y Q8_0 vienen partidos en dos ficheros que deben concatenarse antes de usarlos.
- Sin datos de rendimiento: no es posible estimar latencia, throughput ni calidad (perplejidad/benchmarks) sin medir en propio hardware.
- Arquitectura y contexto desconocidos: la falta de documentación impide saber la ventana real y el comportamiento en prompts largos.

## Enlaces

- Repositorio principal GGUF: https://huggingface.co/mradermacher/Forgotten-Abomination-70B-v5.0-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Forgotten-Abomination-70B-v5.0
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Forgotten-Abomination-70B-v5.0-i1-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Forgotten-Abomination-70B-v5.0-GGUF
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Referencia de uso GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
