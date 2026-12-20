# LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all

## Resumen
WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all es un espejo de preservacion publicado por LOPATA-AI-Hub de una conversion realizada por WaveCut del modelo Qwen4-35B-A3B, originalmente desarrollado por el equipo Qwen, al formato NInfer v3. El modelo base es una variante cuantizada en UD-IQ4_XS (derivada de un GGUF de Unsloth) de una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun indica el propio nombre del modelo.

El proposito declarado del repositorio es servir como copia de respaldo para el escenario "cancion a videoclip" del proyecto LOPATA, una herramienta de guionizacion. No se ha modificado el binario ni el informe de conversion: solo se ha sustituido la model card. El repositorio ocupa 21,6 GB y contiene un unico fichero de pesos en formato propietario NInfer v3.

Su relevancia es limitada fuera del ecosistema NInfer: no es un modelo original ni un fine-tune nuevo, sino un artefacto derivado con licencia Apache 2.0. Para evaluar el modelo subyacente conviene consultar la documentacion oficial del Qwen4-35B-A3B y la conversion original de WaveCut.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (deducida del nombre; no detallada en la model card) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS (formato NInfer v3); tabla n-gram IQ4_NL publicada como repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`), fichero unico de 21.638.727.424 bytes |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura interna ni el proceso de entrenamiento. El identificador del modelo indica una arquitectura Mixture-of-Experts con 35B de parametros totales y 3B activos por token, pero no se especifica el numero de expertos, la atencion utilizada ni la longitud de contexto. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

El unico proceso tecnico documentado es la cadena de conversion: el equipo Qwen creo el modelo original, Unsloth genero una cuantizacion GGUF, WaveCut la convirtio al formato NInfer v3 y LOPATA-AI-Hub publico un espejo sin cambios en el binario. Se incluye un informe de conversion (`Qwen4-35B-A3B-UD-IQ4_XS-ninfer-v3.ninfer.conversion.json`) y un fichero `SHA256SUMS` con el hash `27d44f12ff04f6609391fed9882408aea60644f7623cf0198d451cba17420e48`.

## Capacidades
- Generacion de texto: capacidad generica esperable en un modelo de la familia Qwen4, aunque no documentada en la model card.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los idiomas del repositorio figuran como no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.
- Vision o audio: no disponible.
- Uso especifico declarado: guionizacion de videoclips a partir de canciones dentro del proyecto LOPATA.

## Casos de uso
- Guionizacion de videoclips musicales en LOPATA: el repositorio existe precisamente como respaldo de pesos para el modo "cancion a videoclip". El modelo se carga mediante NInfer y se emplea para generar guiones a partir de la letra o descripcion de la cancion.
- Ejecucion local en Windows con NInfer-all: el binario NInfer-all para Windows (release 2026-12-19.9) permite cargar el fichero `.ninfer` sin infraestructura adicional, lo que facilita pruebas en estaciones de trabajo.
- Inferencia cuantizada con bajo consumo de memoria: al tratarse de una cuantizacion IQ4_XS de un MoE de 35B con 3B activos, es adecuado para entornos donde la VRAM es limitada y se prioriza el coste por token frente a la precision maxima.
- Preservacion y auditoria de artefactos: el repositorio conserva hashes SHA-256, informe de conversion y aviso de atribucion, por lo que sirve como referencia reproducible para verificar la integridad de los pesos.
- Integracion en pipelines de generacion creativa: puede insertarse como motor de texto en herramientas que consuman el formato NInfer v3, siempre que el usuario disponga del runtime correspondiente.
- Evaluacion comparativa de cuantizaciones: al existir una tabla n-gram IQ4_NL emparejada en otro repositorio, permite comparar el comportamiento de la cuantizacion UD-IQ4_XS frente a IQ4_NL en la misma tarea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. El fichero de pesos ocupa 21,6 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM) para cargarlo completo, mas el overhead del runtime.
- GPU recomendadas: no disponible. Por el tamano del fichero, encaja en GPUs con 24 GB o mas (por ejemplo, RTX 4090, RTX 3090, A6000) y en aceleradores de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en GPUs consumer con 24 GB o mas, siempre que el runtime NInfer v3 soporte el formato y la arquitectura MoE.
- Opciones de despliegue: NInfer v3 (runtime propietario del formato) y NInfer-all para Windows. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | 35B totales / 3B activos | no disponible | Apache 2.0 | NInfer v3 | Espejo en LOPATA-AI-Hub |
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | NInfer v3 | Repositorio de WaveCut |
| Qwen4-35B-A3B (modelo base del equipo Qwen) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Repositorio oficial de Qwen |
| Tabla n-gram IQ4_NL de LOPATA-AI-Hub | no aplica (artefacto auxiliar) | no disponible | no disponible | tabla n-gram | Repositorio emparejado |

La comparativa se limita a variantes del mismo modelo porque no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Es un espejo, no un modelo original: cualquier mejora o correccion debe buscarse en el repositorio de WaveCut o en el modelo base de Qwen.
- La model card esta redactada principalmente en ruso y no documenta arquitectura, contexto, idiomas ni entrenamiento.
- El formato NInfer v3 es propietario y requiere el runtime NInfer; no hay evidencia de compatibilidad con ecosistemas estandar como llama.cpp, vLLM u Ollama.
- La cuantizacion UD-IQ4_XS introduce perdida de precision respecto al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones del fichero NOTICE y las condiciones de los artefactos upstream (modelo Qwen y conversion de WaveCut).
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni de validacion externa.
- La fecha de creacion del repositorio (diciembre de 2026) y el nombre del modelo (Qwen4) deben verificarse contra las fuentes oficiales antes de usarlo en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Repositorio original de WaveCut: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all/tree/8b9b81171545662df45815b77aed3d28c6fd16ab
- Tabla n-gram IQ4_NL emparejada: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer-all para Windows (release): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.9
- Proyecto LOPATA: https://github.com/PiTrolKun/LOPATA
- Descarga directa de pesos: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all/resolve/main/Qwen4-35B-A3B-UD-IQ4_XS-ninfer-v3.ninfer
