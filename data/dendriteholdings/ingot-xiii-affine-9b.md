# dendriteholdings/Ingot-XIII-Affine-9B

## Resumen

Ingot-XIII-Affine-9B es un espejo publico de un checkpoint cuantizado en formato GGUF que gano la competicion del subnet Ingot de Bittensor, una red donde mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el en terminos de divergencia KL. El modelo deriva de `dendriteholdings/Affine-9B-head`, un modelo base de aproximadamente 8.953 millones de parametros, y ha sido publicado por el autor `dendriteholdings` con la libreria `llama.cpp`.

Su relevancia es metodologica mas que funcional: no se trata de un modelo nuevo con entrenamiento propio, sino de un ejercicio de destilacion por cuantizacion donde se mide la fidelidad al profesor BF16 token a token. El checkpoint ganador reporta una KL de 0,05995 frente a 0,06212 del anterior campeon. El repo ocupa 4,1 GB y los pesos son exactamente los subidos por el minero (uid 95, hotkey `5CagzdbqJJaoRu65DuFeqrCXkbfTeiHYQSciyB86bCvm7Bee`), sin retoques por parte del publicador.

La ficha se basa unicamente en los metadatos del Hub y en la model card disponible; no hay informacion publicada sobre dataset de entrenamiento, idiomas, licencia ni benchmarks estandar. El despliegue requiere un fork especifico de llama.cpp, ya que el `llama.cpp` estandar no carga este GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `dendriteholdings/Affine-9B-head`; tipo Transformer presumiblemente, no confirmado en la documentacion) |
| Parametros totales | 8.953.803.264 (metadatos Hub) |
| Parametros activos | no disponible (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (no se especifica el esquema exacto; es un modelo cuantizado de un profesor BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-XIII-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna del modelo base `Affine-9B-head`: no se documenta si es un transformer denso, MoE o hibrido, ni el tipo de atencion empleado. Lo unico confirmado es el numero de parametros (aproximadamente 8,95 mil millones segun los metadatos del Hub) y que el artefacto publicado es una cuantizacion derivada del modelo base mediante la relacion `base_model_relation: quantized`.

El "entrenamiento" en este caso es un proceso de cuantizacion competitiva. Los mineros de Ingot reciben un profesor fijo en BF16 y deben producir una copia cuantizada que maximice la fidelidad al mismo, medida como KL(teacher ‖ model) por token de respuesta sobre las distribuciones de siguiente token, agregada por dominios ponderados por su cuota de muestras. El checkpoint premiado corresponde a la submision `174184e4-cbd0-4f23-9844-2039ab799faf` del minero uid 95. No se documenta numero de tokens de calibracion, composicion del dataset de evaluacion, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatible con la API de endpoints del Hub (`endpoints_compatible`).
- No hay informacion publicada sobre razonamiento, codigo, matematicas, vision u otras modalidades.
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta comportamiento agentico ni multi-step reasoning.
- Capacidades multilingues: no disponibles.
- Como caracteristica tecnica relevante, el modelo ha sido optimizado para minimizar la divergencia KL respecto a su profesor BF16, es decir, para reproducir la distribucion de salida del profesor.

## Casos de uso

- Investigacion en cuantizacion de LLMs: sirve como referencia empirica de hasta que punto una copia cuantizada puede acercarse a un profesor BF16 medido por KL token a token (0,05995 frente a 0,06212 del modelo anterior).
- Evaluacion de fidelidad de destilacion: util para reproducir el esquema de evaluacion del subnet Ingot y comparar futuros checkpoints con metricas de divergencia.
- Punto de partida en pipelines de Bittensor: desarrolladores que quieran construir detectores o validadores en el subnet Ingot pueden estudiar este checkpoint como ejemplo de referencia con puntuacion conocida.
- Experimentos academicos de compresion: al tener un modelo base identificable (`Affine-9B-head`) y un checkpoint cuantizado emparejado, permite medir degradacion por cuantizacion en tareas de generacion de texto.
- Despliegue experimental con llama-server: gracias a la API compatible de llama.cpp, puede servir como backend de pruebas con la CLI documentada en la model card en entornos donde ya se use DendriteLabs/llama.cpp.
- Prototipado conversacional: el tag `conversational` y pipeline `text-generation` permiten integrarlo como chatbot basico en pruebas internas, siempre asumiendo que no hay datos de calidad ni de idiomas publicados.

## Benchmarks y rendimiento

Unica metrica publicada en la model card:

| Metrica | Ingot-XIII-Affine-9B | Campeon anterior |
|---|---|---|
| KL(teacher ‖ model) por token de respuesta (eval del subnet) | 0,05995 | 0,06212 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 4,1 GB, de modo que una carga completa en GPU cabe aproximadamente en 4-6 GB de VRAM adicionales para el contexto y buffers.
- GPU recomendadas: cualquier GPU consumer moderna con >=8 GB (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el GGUF en `-ngl 99`. Para produccion con concurrencia alta se recomienda A100, H100 o L40S.
- Cabe en GPU consumer: si, para inferencia individual con cuantizacion de ~4 bits y ventanas de contexto moderadas.
- Opciones de despliegue: `llama-server` del fork DendriteLabs de llama.cpp en el commit `40e2018` (`-m Ingot-XIII-Affine-9B.gguf -ngl 99 -fa on --jinja`). **El llama.cpp estandar no lo ejecuta**; vLLM, Ollama y TGI no estan documentados como compatibles.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XIII-Affine-9B | 8,95 B | no disponible | KL 0,05995 vs profesor (eval Ingot) | no disponible | GGUF en Hub, requiere fork llama.cpp |
| Ingot-genesis-Affine-9B-4GB | no disponible (misma familia, ~4 GB) | no disponible | no disponible | no disponible | GGUF en Hub, mismo layout de referencia |
| Modelo anterior al campeon (Ingot XIII) | no disponible | no disponible | KL 0,06212 | no disponible | no disponible en esta ficha |

Los unicos comparables identificables son otros checkpoints de la misma familia Ingot/Affine. No se dispone de datos para comparar con modelos generales de tamanos similares (8-9 B) porque no hay benchmarks estandar publicados.

## Limitaciones y advertencias

- Licencia no disponible: el uso comercial requiere contactar con el autor o verificar la licencia del modelo base `dendriteholdings/Affine-9B-head`.
- Idiomas soportados no documentados: no se garantiza calidad en castellano ni en otros idiomas.
- Contexto no documentado: no se recomienda asumir ventanas largas sin medir el comportamiento real.
- Riesgo de alucinacion: sin datos de entrenamiento ni evaluaciones estandar, no se puede caracterizar el nivel de alucinacion.
- Dependencia de un fork no oficial de llama.cpp (DendriteLabs, commit `40e2018`): limita la portabilidad y puede requerir cambios si el proyecto deriva.
- Modelo optimizado para fidelidad a un profesor, no para calidad intrinseca: la metrica KL no garantiza buen rendimiento en tareas reales.
- Procedencia competitiva: los pesos son un upload de un minero de Bittensor, sin verificacion publica adicional mas alla del proceso del subnet.
- Repo recien creado (0 descargas, 0 likes): minimo respaldo de la comunidad.
- No es compatible con endpoints estandar de llama.cpp; requiere `--jinja` y flags especificos para cargar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XIII-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia del layout/tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork requerido de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit exacto: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
