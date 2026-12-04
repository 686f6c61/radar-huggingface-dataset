# FlagRelease/MiniCPM5-15B-A2.5B-BF16-kunlunxin-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo base de tipo agente nativo para entornos edge desarrollado por ModelBest. Emplea una arquitectura MoE (mezcla de expertos) dispersa con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que le permite ofrecer capacidades de razonamiento y de agente con un coste computacional por token propio de un modelo mucho mas pequeno. Esta pensado para ejecutarse en dispositivos como telefonos inteligentes y ordenadores personales, asi como en infraestructura de centro de datos.

La version recogida en esta ficha es una adaptacion cross-chip realizada por la comunidad Zhongzhi FlagOS sobre la pila unificada multi-chip FlagOS, concretamente para la plataforma Kunlunxin (P800) en formato BF16. FlagOS ha publicado variantes para diez plataformas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1), con variantes BF16 para ocho plataformas de chips de IA y W4A8 para las plataformas CPU de Mac M5 y CIX P1. El modelo es relevante porque demuestra la portabilidad de un modelo MoE de 15B a hardware no NVIDIA manteniendo el rendimiento del original.

Segun los datos publicados por ModelBest, el modelo obtuvo 11 puntos en el Artificial Analysis Intelligence Index, situandose primero entre los modelos de menos de 20.000 millones de parametros. Con una estrategia de test-time scaling de tipo "generar-verificar-refinar" alcanzo 123 de 126 puntos en la final del Campeonato Chino de Matematicas (CMO 2026) y 32 puntos en la auto-evaluacion del IMO 2026, por encima del corte de medalla de oro de 29 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (minicpm5_moe, custom_code) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.500 millones (2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta version); W4A8 en variantes CPU para Mac M5 y CIX P1 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards, indice model.safetensors.index.json) |
| Tamano del repositorio | 30,0 GB |
| Hardware de referencia | Kunlunxin P800 |
| Tensor parallel | 1 |
| Runtime de inferencia | vLLM 0.32.0 con plugin FlagOS (VLLM_PLUGINS=fl) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un transformer de mezcla de expertos (MoE) dispersa con 15B parametros totales y 2.5B activos. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni el numero de capas. El identificador de arquitectura en Hugging Face es `minicpm5_moe` con `custom_code`, lo que implica que requiere confiar en codigo remoto o disponer de la implementacion especifica para cargar los pesos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo. La model card menciona el uso de test-time scaling mediante un enfoque "generar-verificar-refinar" que mejora el rendimiento en tareas de matematicas competitivas. Esta version concreta es una adaptacion de pesos a la plataforma Kunlunxin: mantiene los pesos en BF16 y se ejecuta sobre vLLM 0.32.0 con el plugin FlagOS, sin que se documenten cambios en el entrenamiento respecto al modelo original de ModelBest.

## Capacidades

- Generacion de texto y razonamiento general en chino e ingles.
- Razonamiento matematico avanzado: resultados destacados en CMO 2026 e IMO 2026 segun la model card.
- Capacidades de agente nativo: la model card lo describe como "native edge-agent base model".
- Tool calling / function calling para tareas multi-paso.
- Integracion con frameworks de agente como Codex y Claude Code.
- Desarrollo de codigo y analisis de documentos mediante inferencia local.
- Ejecucion de tareas multi-paso con llamadas a herramientas.
- Test-time scaling mediante "generar-verificar-refinar".
- Idiomas: chino e ingles; no se documentan otros idiomas.

## Casos de uso

- Agente de codigo en local: el modelo puede conectarse a frameworks como Codex o Claude Code y ejecutar tareas de desarrollo multi-paso en un portatil o estacion de trabajo, sin depender de la nube, gracias a sus 2.5B parametros activos.
- Asistente de analisis de documentos en dispositivo: al ejecutarse en hardware edge (Mac M5, CIX P1 en variante W4A8), permite procesar y resumir documentos localmente preservando la privacidad de los datos.
- Razonamiento matematico asistido: util para tutoria o verificacion de problemas de competicion, apoyandose en el modo de test-time scaling "generar-verificar-refinar" que le permitio alcanzar 123/126 en CMO 2026.
- Automatizacion de tareas multi-paso con herramientas: mediante tool calling puede orquestar llamadas a APIs, consultas a bases de datos o ejecucion de scripts en pipelines de agente.
- Despliegue en centros de datos con hardware no NVIDIA: la adaptacion a Kunlunxin P800 y otras ocho plataformas permite reutilizar infraestructura Ascend, Hygon, Metax o Moore Threads sin cambiar de modelo.
- Prototipado de agentes en edge con bajo coste: al activar solo 2.5B parametros por token, el coste de inferencia y los requisitos de memoria son inferiores a los de un modelo denso de 15B, lo que facilita su ejecucion en dispositivos con recursos limitados.
- Evaluacion comparativa de rendimiento cross-chip: util para equipos que necesitan medir el mismo modelo en distintas plataformas de aceleradores dentro de la pila FlagOS.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa entre la version original NVIDIA y esta adaptacion Kunlunxin FlagOS):

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-BF16-kunlunxin-FlagOS |
|---|---:|---:|
| Math_500 | 96,40 | 97,60 |
| GPQA_Diamond | 86,9 | 86,00 |

Referencia de la version NVIDIA: vLLM 0.32.0 nativo sobre H100. Los benchmarks de la adaptacion Kunlunxin se obtuvieron sobre hardware P800 con la imagen de entrega fijada y miden inferencia de texto en chino.

Otros datos citados en la model card (sin tabla detallada):
- Artificial Analysis Intelligence Index: 11 puntos, primer puesto entre modelos de menos de 20B parametros.
- CMO 2026 (final): 123 de 126 puntos con test-time scaling "generar-verificar-refinar"; reconocimiento oficial de medalla de oro.
- IMO 2026 (auto-evaluacion): 32 puntos, por encima del corte de medalla de oro de 29 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda al menos 40-48 GB disponibles.
- GPU de referencia documentada: Kunlunxin P800 con tensor parallel size 1.
- Plataformas soportadas por FlagOS: T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1.
- En consumer GPU: la variante BF16 no cabe en GPUs de 24 GB (RTX 4090) sin cuantizacion adicional; las variantes W4A8 para CPU (Mac M5, CIX P1) reducen los requisitos y permiten ejecucion en dispositivos edge.
- Opciones de despliegue: vLLM 0.32.0 con plugin FlagOS (VLLM_PLUGINS=fl); la model card documenta el uso de contenedores Docker con la imagen `harbor.baai.ac.cn/flagrelease-public/minicpm5-15b-a2.5b-kunlunxin001-...`; no se documentan opciones llama.cpp, Ollama ni TGI para esta variante.
- Memoria compartida recomendada: 32 GiB (`--shm-size 32g`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta version) | 15B / 2.5B | no disponible | apache-2.0 | Hugging Face y ModelScope (FlagRelease) |
| MiniCPM5-15B-A2.5B (original NVIDIA) | 15B / 2.5B | no disponible | apache-2.0 | Referencia de benchmark en la model card |
| Alternativas de la misma categoria (MoE edge <20B) | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con modelos alternativos concretos (por ejemplo, otros MoE edge de la misma franja de parametros). La unica comparacion documentada es la de la propia model card frente a la version original NVIDIA, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente en chino e ingles, puede presentar sesgos culturales y linguisticos en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento abierto o sin verificacion.
- Limitaciones de idioma: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Longitud de contexto: no disponible; conviene verificarla en `config.json` antes de disenar aplicaciones con ventanas largas.
- Requiere `custom_code` y `trust_remote_code`: la carga de pesos depende de la implementacion especifica de la arquitectura `minicpm5_moe`; auditar el codigo antes de usarlo en produccion.
- Dependencia de la pila FlagOS: esta variante esta pensada para la imagen Docker y el plugin vLLM de FlagOS sobre Kunlunxin; el soporte fuera de ese entorno no esta documentado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones de la imagen Docker y de las dependencias de FlagOS, que pueden tener terminos propios.
- Resultados de benchmark autoinformados: los datos de CMO 2026 e IMO 2026 son auto-evaluaciones publicadas por el autor; no se han verificado de forma independiente en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de terceros limitado, lo que puede reducir el soporte comunitario.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-kunlunxin-FlagOS
- ModelScope (portal FlagRelease): https://modelscope.cn/models/FlagRelease/MiniCPM5-15B-A2.5B-BF16-kunlunxin-FlagOS
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/minicpm5-15b-a2.5b-kunlunxin001-gems5.5.0-tree0.7.0-cx0.14.1-plugin0.5.0-vllm0.32.0-sglangnone-sglangflnone-cp310-pt29-xrt537-x64-5.0.21.43`
- Repositorio de vLLM (runtime de referencia): https://github.com/vllm-project/vllm
- Modelo original de ModelBest: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
