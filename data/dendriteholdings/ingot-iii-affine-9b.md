# dendriteholdings/Ingot-III-Affine-9B

## Resumen

Ingot-III-Affine-9B es un modelo de generacion de texto de 8.953.803.264 parametros (aproximadamente 8,95 mil millones) publicado por dendriteholdings en Hugging Face. Se trata de una cuantizacion GGUF de un modelo base denominado `dendriteholdings/Affine-9B-head`, distribuida como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador selecciona la copia que permanece mas cerca del original.

El modelo compite en una tarea de destilacion por cuantizacion: se evalua la divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y las del modelo cuantizado, ponderando los dominios por su peso en las muestras. En su evaluacion ganadora, Ingot-III-Affine-9B obtuvo una KL de 0,03624 frente a 0,05070 del modelo que desbancó.

Su relevancia es acotada pero tecnica: no es un modelo entrenado desde cero, sino una cuantizacion optimizada de un modelo de 9B que requiere un fork especifico de llama.cpp (DendriteLabs) en el commit `40e2018` para ejecutarse, ya que llama.cpp estandar no lo soporta. El repositorio ocupa 6,0 GB y se distribuye en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `dendriteholdings/Affine-9B-head`; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion del modelo base; no se especifica el tipo exacto de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-III-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `Affine-9B-head` ni sobre los datos de entrenamiento originales. La model card indica unicamente que Ingot-III-Affine-9B es una cuantizacion (`base_model_relation: quantized`) de ese modelo base, con los pesos subidos por el minero de Bittensor con hotkey `5H3Rp9vZrCAeGMQ9zdyBukyTTpm16e46FFG4NZJwhSb3GhzF` (uid 130), coronada a partir de la submission `3819f73f-c946-4f3f-ab99-15a0935dab43`.

El proceso de entrenamiento relevante no es un preentrenamiento clasico, sino una optimizacion de cuantizacion guiada por la fidelidad al profesor: los mineros producen copias cuantizadas del profesor fijo y el validador mide la divergencia KL por token de respuesta frente al profesor en BF16, ponderando los dominios por su proporcion en las muestras. El modelo ganador minimiza esa KL (0,03624 frente a 0,05070 del modelo anterior). El GGUF mantiene el layout y el tokenizador de `dendriteholdings/Ingot-genesis-Affine-9B-6GB`.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del Hub).
- Ejecucion mediante llama.cpp, concretamente el fork de DendriteLabs en el commit `40e2018`, con soporte de `--jinja` para plantillas de chat.
- No se documentan capacidades de razonamiento extendido, vision, audio, tool calling ni agentes en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en dispositivos con recursos limitados: al ser un GGUF de aproximadamente 6,0 GB con 8,95B parametros, puede ejecutarse en GPU de consumo mediante el fork de llama.cpp especificado, sirviendo como alternativa compacta a un modelo profesor mayor.
- Evaluacion de tecnicas de cuantizacion: el modelo es un caso de referencia para investigar como la optimizacion de pesos cuantizados reduce la divergencia KL respecto al profesor en BF16.
- Investigacion sobre subnets de Bittensor: permite reproducir el pipeline de evaluacion de Ingot (KL ponderada por dominio) y comparar submissions.
- Despliegue de chat conversacional en entornos controlados: con `llama-server` y `--jinja` se puede exponer una API compatible con endpoints para prototipos internos.
- Benchmarking de fidelidad de cuantizacion: util como baseline cuantizado para medir la degradacion respecto al modelo base `Affine-9B-head`.
- Experimentacion con forks de llama.cpp: sirve para validar el soporte de layouts GGUF personalizados y el commit concreto `40e2018` en pipelines de CI.

## Benchmarks y rendimiento

| Metrica | Ingot-III-Affine-9B | Modelo anterior ("king") |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,03624 | 0,05070 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 6,0 GB, por lo que se necesita al menos ese espacio en memoria (mas overhead de contexto y KV cache). No se proporcionan cifras exactas de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. El comando de ejemplo usa `-ngl 99` (offload completo a GPU) con `-fa on` (flash attention).
- Cabe en GPU de consumo: si, dado el tamano de 6,0 GB del GGUF, aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (fork de DendriteLabs, commit `40e2018`) mediante `llama-server`; llama.cpp estandar no ejecuta el modelo.
- Latencia y throughput estimados: no disponibles.

Comando de ejecucion documentado:

```
git clone https://github.com/DendriteLabs/llama.cpp && cd llama.cpp && git checkout 40e2018879d328e41cb0695ecaa862755172612c
cmake -B build -DGGML_CUDA=ON && cmake --build build -j
build/bin/llama-server -m Ingot-III-Affine-9B.gguf -ngl 99 -fa on --jinja
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-III-Affine-9B | 8,95B | no disponible | KL 0,03624 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face (mismo layout y tokenizador) |
| Modelo "king" anterior | no disponible | no disponible | KL 0,05070 en la misma evaluacion | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Requiere un fork especifico de llama.cpp (DendriteLabs, commit `40e2018`); llama.cpp estandar no lo ejecuta, lo que limita su portabilidad y mantenimiento.
- Es una cuantizacion de un modelo base, no un modelo entrenado de forma independiente; su calidad esta acotada por la del profesor y por la fidelidad de la cuantizacion.
- No se documentan idiomas soportados ni longitud de contexto, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser una cuantizacion agresiva, puede presentar degradacion adicional frente al profesor.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado el 2026-12-15, por lo que carece de validacion comunitaria.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido.
- Los pesos son la subida literal del minero; la model card atribuye el credito al minero y no ofrece garantias sobre el proceso de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-III-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit concreto: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Sitio de Ingot: https://theingot.ai/
