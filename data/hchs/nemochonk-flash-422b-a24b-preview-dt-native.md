# HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native

## Resumen

NemoChonk-Flash-422B-A24B-Preview-DT-Native es una conversion comunitaria sin perdida del checkpoint original mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario HCHs dentro del proyecto doit. No es un modelo nuevo ni reentrenado: reproduce todos los tensores originales con sus formas y tipos de datos intactos, incluidos los expertos MXFP4 empaquetados y sus escalas, sin aplicar cuantizacion adicional. El autor declara que no se ha efectuado entrenamiento ni recuantizacion alguna.

El checkpoint base es un modelo de mezcla de expertos (MoE) de Mistral con 422B de parametros totales y 24B activos por token, orientado a texto y vision. Esta variante lo empaqueta en el formato nativo propio del motor doit (.dt), dividido en tres ficheros: nucleo del modelo de lenguaje, expertos enrutados y codificador de vision. El repositorio ocupa 258,3 GB y la inferencia de texto se describe como experimental.

Su relevancia reside en habilitar la ejecucion de un modelo de 422B de parametros en hardware de consumo (se han documentado pruebas en una Radeon 8060S integrada con 64 GiB de RAM) mediante lectura paginada de expertos desde SSD, a cambio de una latencia muy condicionada por el ancho de banda de almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE): 18.432 expertos enrutados principales, expertos compartidos, router, MTP con 512 expertos, codificador de vision con patch merger y adapter |
| Parametros totales | 422B (segun el identificador del checkpoint base) |
| Parametros activos | 24B por token (segun el identificador); 10 expertos seleccionados por capa MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (formato nativo de Mistral, sin recuantizar). Perfiles derivados Q3 (175,57 GB), Q2 (162,89 GB) y Q1 (150,21 GB) con bits de signo y selectores de vector de 4 elementos |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta license: other) |
| Formato de pesos | Propietario del motor doit (.dt): flash-core.dt, flash-experts.dt y flash-vision.dt |
| Tamano del repositorio | 258,3 GB |
| Dispositivos de ejecucion | do-it runtime; rutas optimizadas para AMD RDNA 3 (WMMA) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 18.432 expertos enrutados principales y expertos compartidos, mas un modulo MTP (multi-token prediction) con 512 expertos adicionales. La caracteristica diferencial del checkpoint es que Mistral distribuye los expertos enrutados ya en MXFP4 empaquetado con escalas, y esta conversion preserva esa representacion bit a bit. El verificador de doit reconstruye cada flujo de safetensors original y comprueba su SHA-256 contra el manifiesto aguas arriba, lo que acredita fidelidad de almacenamiento, pero no paridad de inferencia.

No se han publicado en la informacion disponible datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. Tampoco hay innovaciones tecnicas del modelo base documentadas en esta ficha. Las innovaciones descritas pertenecen al motor de ejecucion: lectura paginada de expertos con perfil de enrutado estatico y reutilizacion exacta de prefijos de tokens, tiles WMMA de prefill para RDNA 3, FlashAttention en BF16 partido con FlashDecoding Split-K, reduccion fusionada del indexer, actualizaciones GDP multicanal y reducciones vectorizadas de 16 bytes. La inferencia de vision y la calidad en contexto largo estan sin verificar.

## Capacidades

- Generacion de texto autoregresiva mediante el runtime de doit, marcada como experimental.
- Razonamiento y generacion de codigo: no hay evaluaciones publicadas que lo confirmen, aunque el checkpoint base es un modelo generalista de gran escala.
- Prediccion multi-token (MTP) con 512 expertos dedicados; el autor reporta pruebas cortas con MTP3.
- Vision: el repositorio incluye codificador de vision, patch merger y adapter, pero la calidad de vision esta sin verificar.
- Sojan soporte de tool calling, agentes o razonamiento multi-paso declarado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Perfiles de cuantizacion agresiva sobre los expertos enrutados (Q3, Q2, Q1) para reducir el espacio en disco, manteniendo nucleo, vision y expertos draft MXFP4 identicos a la version Native.
- Reutilizacion de prefijos y construccion de plantillas de prompt para amortizar el prefill.

## Casos de uso

- Despliegue de un modelo de 422B en equipos de escritorio con GPU integrada y 64 GiB de RAM: el formato .dt permite mantener los pesos en SSD e ir cargando experto a experto, de modo que un investigador con hardware modesto puede probar el checkpoint base sin acceso a clusters.
- Experimentacion con cuantizacion de expertos MoE: los perfiles Q3, Q2 y Q1 permiten comparar cotas de compresion (175,57 GB frente a 258,3 GB) sobre la misma arquitectura y medir el impacto de los bits de signo y selectores vectoriales.
- Auditoria de integridad de conversiones: el verificador reconstruye los flujos safetensors y valida SHA-256 contra el manifiesto de Mistral, lo que sirve como patron para validar otras conversiones comunitarias.
- Investigacion sobre execution offload por almacenamiento: los datos de latencia publicados (19,46 s hasta el primer token en una peticion de 26 tokens sobre SSD USB externo) permiten calibrar modelos teoricos de rendimiento limitado por ancho de banda de disco.
- Desarrollo de kernels HIP orientados a RDNA 3: el repositorio documenta rutas de prefill con WMMA y atencion con split-K que otros proyectos de inferencia Hip puede reutilizar.
- Evaluacion comparativa de formatos propietarios frente a GGUF o safetensors: disponer de una conversion con mapa de extension (nucleo, expertos, vision) facilita estudiar costes de paginacion de pesos residentes en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

Los unicos datos de rendimiento son de infraestructura, medidos por el autor:

| Medicion | Valor reportado |
|---|---|
| Tiempo hasta el primer token, peticion de 26 tokens, tras carga de modelo | 19,46 s (frente a 40,32 s antes de la optimizacion) |
| Maquina de prueba | 1x Radeon 8060S (iGPU), 64 GiB de RAM, SSD USB externo, Windows |
| Reutilizacion de prefijo | 14 tokens fijos de plantilla |
| Construccion inicial de plantilla | ~25 s durante la preparacion |
| Restauracion posterior del estado de prefijo | ~0,15 s |
| Validacion funcional | 2 pruebas cortas de generacion, incluida MTP3 |
| Comprobaciones externas adicionales | 6 generaciones sobre Flash Q3, Q2 y Q1 en SSD externo |

## Requisitos de hardware

- VRAM: el runtime se ejecuta con offload en RAM/SSD, por lo que no se requiere VRAM equivalente a los 422B. El autor soporta 64 GiB de memoria de sistema.
- Almacenamiento: 258,3 GB para la version Native; 175,57 GB (Q3), 162,89 GB (Q2) y 150,21 GB (Q1). El propio autor advierte de "trafico sustancial de SSD" en sistemas de 64 GiB.
- GPU: las optimizaciones documentadas se dirigen a AMD RDNA 3 (tiles WMMA para prefill, kernels HIP). No se han publicado resultados para NVIDIA (A100, H100, RTX 4090).
- Inferencia en GPU de consumo: validada en una Radeon 8060S integrada; no hay datos de RTX 4090 ni de otras GPU de consumo.
- Despliegue: exclusivamente mediante el motor doit (python server.py --model doit-flash o interfaz web del proyecto). El formato .dt no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia: ver la tabla de benchmarks; el rendimiento absoluto esta acotado por el ancho de banda del almacenamiento y la memoria huésped disponible. El throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native | 422B totales / 24B activos | No disponible | .dt propio de doit | mistral-5-ecosystem-open-weight-license | Conversion sin perdida comunitaria; inferencia experimental |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | No disponible | safetensors (MXFP4 en expertos) | mistral-5-ecosystem-open-weight-license | Checkpoint original de Mistral; es la referencia de fidelidad |
| HCHs/...-DT-Q3 / Q2 / Q1 | 422B totales / 24B activos | No disponible | .dt propio de doit | mistral-5-ecosystem-open-weight-license | Mismos enrutados recompuestos (bits de signo y selectores); downgrade no verificado en calidad |

No se ha encontrado en la informacion disponible una comparativa frente a modelos de otra familia (por ejemplo, MoE de tamano equivalente de otros proveedores).

## Limitaciones y advertencias

- Formato propietario: los pesos solo son legibles por el runtime doit; no hay conversion anunciada a GGUF, safetensors ni compatibilidad con los motores de inferencia habituales.
- Inferencia de texto calificada explicitamente como experimental por el autor; solo se han ejecutado dos pruebas cortas de generacion.
- Vision y calidad en contexto largo sin verificar.
- El verificador demuestra fidelidad de almacenamiento (SHA-256 frente al manifiesto original), no paridad de inferencia frente al checkpoint de Mistral.
- El rendimiento depende criticamente de la velocidad del SSD y de la RAM disponible; el autor cuantifica el trafico de almacenamiento como sustancial en 64 GiB.
- Licencia mistral-5-ecosystem-open-weight-license: es una licencia "open weight" con condiciones, no permisiva estandar; conviene revisar el fichero LICENSE.md antes de cualquier uso comercial.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica en la informacion disponible; dado que el modelo no ha sido alineado en esta release (no hubo entrenamiento), no debe esperarse ningun cambio de comportamiento respecto al checkpoint base.
- El repositorio tiene 0 descargas y 1 like: el ecosistema de ejecucion es muy incipiente y el soporte comunitario es minimo.
- Los ficheros deben descargarse completos en el mismo directorio; mezclar perfiles Q con Native puede producir ejecuciones incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native
- Checkpoint original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Ficheros del modelo: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native/tree/main
- Checksums y informe de reconstruccion: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native/blob/main/flash-native.json
- Perfiles Q3: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3
- Perfil Q2: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q2
- Perfil Q1: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q1
- Motor y conversor doit: https://github.com/hanchangha1127/doit
- Guia de configuracion: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Metodo y calidad de cuantizacion: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md#flash-q3-q2-and-q1-v2
- Notas de configuracion y velocidad de Flash: https://github.com/hanchangha1127/doit/blob/main/docs/flash.md
- Notas de ejecucion y verificacion: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md
- Mediciones de prefill: https://github.com/hanchangha1127/doit/blob/main/reports/flash-prefill.json
- Revision del runtime con tiles WMMA: https://github.com/hanchangha1127/doit/tree/985795f7a2388fc8b613c02faaa734b3bf23f1fc
- Actualizacion de prefill de Flash: https://github.com/hanchangha1127/doit/commit/721f85e5d0ef0a62ce6a0e1560d40c52451849ce
- Revision con prefill HIP agrupado: https://github.com/hanchangha1127/doit/tree/0327379edbec85b297fbbe35eb9e3fc15ba3df1c
