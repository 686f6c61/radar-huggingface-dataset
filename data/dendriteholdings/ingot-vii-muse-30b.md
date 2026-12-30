# dendriteholdings/Ingot-VII-Muse-30B

## Resumen

Ingot-VII-Muse-30B es un modelo de generacion de texto en formato GGUF publicado por dendriteholdings como espejo publico de una cuantizacion ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que se mantiene mas cerca de el. El modelo deriva de meta-models/Muse-Glimmer-1.5-30B (relacion `quantized`) y corresponde a la submission `e7f5cece-e200-4de8-8ae9-32b10ec6413a` del minero con hotkey `5CyiREwWTj7NRWjJp2WdYNavEV21LikSqTdeiSAaeBr1PyDK` (uid 207).

Los pesos son la subida del minero byte a byte. El repositorio ocupa 10,8 GB y declara 27.854.794.240 parametros completos en los metadatos del Hub, lo que lo situa en la categorIa de modelos de aproximadamente 28.000 millones de parametros con cuantizacion agresiva. No es un modelo entrenado desde cero, sino una destilacion por cuantizacion: su valor reside en la fidelidad al profesor BF16 medida con la divergencia KL por token de respuesta.

Su relevancia es acotada y muy especifica: sirve como referencia para evaluar tecnicas de cuantizacion y como ejemplo de flujo de competicion descentralizada de modelos. La model card advierte de que llama.cpp estandar no ejecuta este GGUF y que es necesario un fork concreto de Dendrite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; pesos en GGUF) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (un unico fichero GGUF de ~10,8 GB, que corresponde a una cuantizacion de aproximadamente 3 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-VII-Muse-30B.gguf`) |

Datos adicionales del repositorio: tag de libreria `llama.cpp`, pipeline `text-generation`, etiquetas `gguf`, `ingot`, `bittensor`, `conversational` y `endpoints_compatible`. Fecha de creacion y ultima actualizacion: 30 de diciembre de 2026. Descargas y likes: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, parametros activos o composicion del dataset). Lo unico documentado es el procedimiento de obtencion: el modelo parte de meta-models/Muse-Glimmer-1.5-30B y ha sido cuantizado por un minero de la subred Ingot de Bittensor, donde el validador evalua candidatos comparando la distribucion de probabilidad del siguiente token frente al profesor BF16 en los tokens de respuesta de un conjunto de evaluacion, agregando dominios ponderados por su peso en las muestras.

La metrica reportada es la divergencia KL entre profesor y modelo, por token de respuesta. El modelo aqui descrito obtiene KL 0.01880 en su evaluacion ganadora, frente a 0.02200 del modelo que destrono en la misma evaluacion (valores mas bajos indican mayor fidelidad). No consta en la informacion disponible ningun entrenamiento adicional con RLHF, DPO o ajuste fino por parte del autor del espejo; el espejo publica los pesos del minero sin modificarlos.

La innovacion tecnica relevante es de infraestructura, no de arquitectura: el GGUF emplea el diseno de layout y tokenizer de dendriteholdings/Ingot-genesis-Muse-30B-11GB, y requiere el fork de Dendrite del llama.cpp de PrismML en el commit `40e2018` para ejecutarse. Llama.cpp estandar no lo soporta.

## Capacidades

- Generacion de texto conversacional en un unico turno o en cadenas de turnos, segun el pipeline declarado (`text-generation`, etiqueta `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`), pensada para servir el modelo mediante `llama-server`.
- Uso con plantilla de chat Jinja, invocada en el ejemplo de la model card con el flag `--jinja`.
- Ejecucion acelerada por GPU con descarga de capas (`-ngl 99`) y atencion flash (`-fa on`) en el comando documentado.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada, por lo que no debe asumirse.
- Capacidades multilingues: no acreditadas; el campo de idiomas aparece como no disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo es un candidato con metrica KL documentada (0.01880) frente a un profesor BF16 concreto, por lo que sirve como punto de referencia reproducible para comparar metodos de cuantizacion en un rango de ~3 bits por peso.
- Investigacion en competiciones descentralizadas de modelos: resulta util para estudiar como se formula una metrica objetiva de fidelidad (KL ponderada por dominio) y como se verifican resultados en una subred de Bittensor.
- Servicio local conversacional autoalojado: con ~10,8 GB en disco puede desplegarse via `llama-server` en una sola GPU de 24 GB con cuantizacion, cubriendo chats ligeros sin depender de APIs externas.
- Integracion en pipelines de evaluacion de fidelidad: permite ejecutar el mismo conjunto de preguntas contra el profesor y contra el GGUF y calcular la KL por token para auditar una cuantizacion propia.
- Pruebas de compatibilidad de herramientas de inferencia: al requerir un fork concreto de llama.cpp, sirve para validar que un despliegue usa las herramientas y commits correctos antes de migrar modelos derivados.
- Demostraciones internas de I+D con modelos de ~28 mM parametros: uso en entornos de laboratorio donde interesa el tamano del modelo base y no sus garantias de calidad conversacional, siempre que se valide el rendimiento en la tarea concreta.
- Punto de partida para espejos comunitarios: cualquier re-cuantizacion o redistribucion puede partir de este repo, con la precaucion de que su layout depende de un tokenizer especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la divergencia KL reportada por el autor:

| Metrica | Ingot-VII-Muse-30B (eval ganadora) | Modelo superado (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo), por token de respuesta | 0,01880 | 0,02200 |

Menor KL implica mayor fidelidad al profesor BF16. No hay datos de MMLU, HumanEval, GSM8K ni de otras tareas aguas abajo.

## Requisitos de hardware

- VRAM estimada para inferencia: con un fichero GGUF de 10,8 GB, el peso en memoria ronda 11 GB; anadiendo cache KV y reserva del runtime, se situa aproximadamente entre 12 y 16 GB para contextos moderados (estimacion propia, no documentada).
- GPU recomendadas: no documentadas. Por tamano de pesos y memoria necesaria, son adecuadas GPU de 24 GB o mas, como RTX 4090, RTX 3090, L40S, A6000, A100-40GB y H100-80GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB solo con cuidado y contextos cortos; en 24 GB (RTX 4090, 3090) con holgura razonable.
- Opciones de despliegue: exclusivamente `llama-server` y herramientas derivadas del fork de Dendrite de llama.cpp en el commit `40e2018879d328e41cb0695ecaa862755172612c`. vLLM, TGI y Ollama estandar no estan documentados para este fichero, y llama.cpp estandar no lo ejecuta. Compilacion: `cmake -B build -DGGML_CUDA=ON && cmake --build build -j`. Arranque: `build/bin/llama-server -m Ingot-VII-Muse-30B.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Ingot-VII-Muse-30B | 27,85 mM | no disponible | GGUF (~10,8 GB) | no disponible | Publico en HF; 0 descargas | GGUF con layout y tokenizer de Ingot-genesis-Muse-30B-11GB |
| meta-models/Muse-Glimmer-1.5-30B (profesor) | no disponible | no disponible | no disponible | no disponible | Modelo base de referencia | Profesor BF16 frente al que se mide la KL |
| dendriteholdings/Ingot-genesis-Muse-30B-11GB | no disponible | no disponible | GGUF | no disponible | Publico en HF | Origen del layout y tokenizer; ~11 GB |

No hay datos publicados que permitan comparar el rendimiento del modelo frente a alternativas generalistas de ~30 mM de parametros (Llama, Qwen, Mistral y similares) en tareas aguas abajo, porque los unicos numeros disponibles son de fidelidad al profesor.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse permisividad para uso comercial. Antes de cualquier despliegue en produccion debe confirmarse la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) y los terminos de la subred Ingot.
- El modelo no ha sido entrenado, sino cuantizado a aproximadamente 3 bits por peso. Cabe esperar degradaciones en razonamiento profundo, matematicas, codigo y seguimiento de instrucciones respecto al profesor BF16; el unico control de calidad es la KL reportada.
- Riesgo de alucinacion: no hay evaluaciones de veracidad ni de tasa de alucinacion; en un modelo de este tamano y con cuantizacion agresiva, la generacion de contenido plausible pero falso debe tratarse como riesgo alto.
- Idiomas: sin datos. No puede acreditarse soporte fiable de castellano ni de otros idiomas; la etiqueta `conversational` no especifica calidad por idioma.
- Contexto: longitud de contexto no disponible, lo que impide garantizar ventanas largas o coherencia en conversaciones extensas.
- Dependencia de un fork concreto: el fichero no funciona con llama.cpp estandar y requiere el commit `40e2018` del fork de Dendrite. Actualizaciones del fork o cambios de layout pueden romper la carga del modelo.
- Estado del repositorio: publicado el 30 de diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia de uso comunitario, soporte ni mantenimiento.
- Trazabilidad: los pesos son la subida literal del minero (uid 207); el autor del espejo no los ha verificado ni modificado, y la evaluacion la realizo el propio sistema de validacion de Ingot.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VII-Muse-30B
- Modelo de layout y tokenizer de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Fork de llama.cpp requerido: https://github.com/DendriteLabs/llama.cpp
- Commit utilizado en la evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Modelo base (referencia por identificador): meta-models/Muse-Glimmer-1.5-30B (sin URL proporcionada en la informacion disponible)
