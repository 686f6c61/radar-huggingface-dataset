# dimpablo/thhf-phc-v1

## Resumen

THHF-PHC-v1 es un modelo experimental de generacion de texto desarrollado por el usuario dimpablo, publicado en Hugging Face bajo licencia MIT. Se presenta como una arquitectura neuro-simbolica "zero-transformer" que combina geometria hiperbolica (bolas de Poincare), algebra tropical (semiring min-plus), dinamica port-Hamiltoniana y un compilador a Lean 4 para generar pruebas formales de seguridad antes de la ejecucion. El modelo esta etiquetado para los idiomas ruso y chino y su repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un peso muy reducido.

El modelo se orienta a un nicho muy especifico: razonamiento simbolico con garantias formales verificables, con terminologia asociada a la medicina tradicional china (meridianos, *Wu-Xing*, *Zi-Wu Liu-Zhu*) y a la verificacion de invariantes de seguridad mediante Lean 4. No es un transformer convencional ni sigue el pipeline estandar de la libreria `transformers`, sino que se distribuye con `library_name: custom`.

La relevancia actual del proyecto es limitada: cuenta con 0 descargas y 0 likes en el momento de la consulta, no dispone de resultados de benchmarks publicados en la informacion disponible y su model card no documenta detalles de entrenamiento (tokens, dataset, RLHF). Debe tratarse como una propuesta de investigacion temprana y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; neuro-simbolica hibrida con atlas hiperbolico de Poincare, connectome small-world, algebra tropical min-plus y dinamica port-Hamiltoniana |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru), chino (zh) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de 0,1 GB; componentes citados: `.phb`, `.cnb`, `.tcb`, `libqi_sim.so` y modulos `.lean`) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card consta de cinco componentes: un atlas hiperbolico en la bola de Poincare de dimension 16 (`.phb`) con 151.936 tokens y conceptos alineados mediante Procrustes ortogonal; un connectome small-world (`.cnb`) con 32 columnas hiperbolicas de tipo cortical y enrutamiento bilateral cruzado; un connectome tropical min-plus (`.tcb`) con 618 puertos de estado polar (`Bu+` / `Se-`) donde las rutas no viables se anulan algebraicamente a `+∞`; una dinamica port-Hamiltoniana de meridianos implementada en `libqi_sim.so` como solver de EDO con conservacion de energia, calibrada con proteccion EWC y ritmos circadianos; y una libreria Lean 4 con 40 modulos verificados que compila matrices de pesos binarias en pruebas constructivas de tipo `Nat` y verifica invariantes de seguridad antes de la ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica declarada es la verificacion formal previa a la inferencia mediante `model_to_lean`, junto con la anulacion algebraica de rutas no viables en el semiring tropical. No hay informacion sobre decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto en ruso y chino, segun los idiomas declarados en la model card.
- Razonamiento simbolico con verificacion formal de invariantes de seguridad mediante Lean 4.
- "Proof-carrying AI": el modelo declara generar pruebas constructivas de sus propias restricciones antes de ejecutar la inferencia.
- Enrutamiento sobre una ontologia hiperbolica de 151.936 tokens y conceptos.
- Anulacion algebraica de trayectorias no viables en el connectome tropical.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues limitadas a ru y zh; no se declara soporte de espanol ni ingles.

## Casos de uso

- Verificacion formal de invariantes en sistemas criticos: el modelo declara compilar sus matrices de pesos a pruebas Lean 4 (`lean_core/` y `lean_medical/`) que garantizan la ausencia de ciclos de longitud 2 en canales identicos y el clamping de seguridad en puertos distales (`SAT = 0`), lo que permitiria auditar restricciones antes de desplegar el modelo en entornos regulados.
- Inferencia en CPU sin GPU: con una latencia declarada de 50-95 ms y menos de 25 MB de RAM, el modelo es adecuado para entornos embebidos, dispositivos sin acelerador o despliegues en el borde donde no hay GPU disponible.
- Prototipado de sistemas neuro-simbolicos: investigadores que exploren alternativas a la arquitectura transformer pueden usar los componentes `.phb`, `.cnb` y `.tcb` como banco de pruebas para geometria hiperbolica y algebra tropical.
- Traduccion o generacion de texto ru-zh en dominios tecnicos: al estar etiquetado para ruso y chino, podria emplearse en tareas de generacion controlada en esos idiomas, aunque no hay evidencia publicada de calidad.
- Experimentos de razonamiento con restricciones duras: la anulacion a `+∞` de rutas no viables permite disenar flujos donde ciertas salidas quedan prohibidas por construccion, util en validacion de reglas de negocio.
- Docencia e investigacion sobre verificacion formal: los 40 modulos `.lean` y el compilador `model_to_lean` sirven como material didactico para estudiar la integracion entre aprendizaje automatico y asistentes de pruebas.
- Evaluacion comparativa de arquitecturas no transformer: el modelo puede servir como referencia en estudios que midan coste de inferencia y garantias formales frente a transformers de tamano similar.

## Benchmarks y rendimiento

La model card declara los siguientes datos de verificacion, que no constituyen benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Latencia de inferencia | ~50-95 ms en CPU (sin GPU, < 25 MB de RAM) |
| Cobertura canonica (259 casos clinicos) | 100,0% |
| Coincidencia directa de meridiano | 48,3% |
| Coincidencia *Biao-Li* exterior-interior | 68,3% |
| Coincidencia *Wu-Xing Sheng/Ke* y vasos extraordinarios | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los porcentajes anteriores provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el autor declara ejecucion en CPU con menos de 25 MB de RAM.
- GPU recomendadas: no se requiere GPU; no hay datos sobre aceleracion en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no aplica, ya que el modelo no necesita GPU.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; la libreria es `custom` y los componentes son `.phb`, `.cnb`, `.tcb`, `libqi_sim.so` y modulos `.lean`.
- Latencia y throughput estimados: 50-95 ms por inferencia en CPU segun el autor; no se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (arquitecturas no transformer con verificacion formal en Lean 4), y no se dispone de datos de benchmarks estandar para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado; al ser un modelo neuro-simbolico con verificacion formal de invariantes, la verificacion cubre restricciones de seguridad, no la veracidad del contenido generado.
- Limitaciones de contexto e idioma: solo se declaran ruso y chino; no hay informacion sobre la longitud de contexto ni sobre calidad en otros idiomas, incluido el espanol.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se declaran restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no cuenta con benchmarks independientes, su libreria es `custom` (sin soporte estandar de `transformers`), y la terminologia de la model card (medicina tradicional china, meridianos, ritmos circadianos) no esta respaldada por documentacion tecnica verificable en la informacion disponible.
- Los componentes binarios propietarios (`libqi_sim.so`) y los formatos `.phb`, `.cnb` y `.tcb` no estan documentados en detalle, lo que dificulta la reproducibilidad y la auditoria.
- No se documenta el proceso de entrenamiento ni el dataset, por lo que no es posible evaluar la procedencia de los datos ni posibles problemas de contaminacion.

## Enlaces

- Hugging Face: https://huggingface.co/dimpablo/thhf-phc-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
