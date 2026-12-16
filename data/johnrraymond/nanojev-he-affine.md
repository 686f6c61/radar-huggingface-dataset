# johnrraymond/NanoJev-HE-Affine

## Resumen

NanoJev-HE-Affine (identificador NJHE10J2) es una publicacion de investigacion de John R. Raymond que transforma el modelo Qwen3-0.6B en un "scorer" de decisiones afin de tres direcciones, congelado y especializado. No es un modelo de generacion de texto: las capas transformer contextuales originales se eliminan en inferencia y se sustituyen por una proyeccion fija mas tres brazos afines de 2.048 dimensiones (6.147 coeficientes en total, incluidas las bias) calibrados contra intervenciones del modelo donante nativo. En inferencia solo se ejecutan la tabla de embeddings y la proyeccion publicas, ambas heredadas de Qwen3-0.6B.

El objetivo es permitir evaluacion de decisiones bajo cifrado homomorfico (CKKS) con un coste computacional muy inferior al de ejecutar el transformer completo. La release incluye un worker OpenFHE (`live_he.py`) que procesa peticiones cifradas y devuelve margenes descifrados, con un error numerico maximo absoluto de 7,55e-9 y una ralentizacion de 1,32x frente al Qwen nativo en la campana de tres rondas (441,95 s cifrado frente a 334,97 s nativo y 108,05 s en claro).

Es relevante como prueba de concepto de inferencia privada verificable sobre un modelo pequeno, pero el propio autor advierte que los resultados son experimentales y no constituyen certificacion de seguridad ni admision a produccion. El candidato fuente no supero su puerta completa de cualificacion y el artefacto adaptado no se ha revalidado sobre ese benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-0.6B reescrito matematicamente como scorer afin de tres direcciones (neutral, plus, minus); sin capas transformer contextuales en inferencia |
| Parametros totales | 6.147 coeficientes afinados (tres brazos de 2.048 dimensiones con bias) mas 131.072 coeficientes de proyeccion publica; el checkpoint Qwen3-0.6B de origen no se duplica en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no ejecuta atencion contextual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | NPZ (`model.npz`, `source-candidate.npz`) mas JSON de release y manifiesto SHA-256; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (revision fijada `c1899de289a04d12100db370d81485cdf75e47ca`) y aplica una reescritura matematica: se congela la tabla de embeddings y la proyeccion publica (131.072 coeficientes) y se sustituye el bloque transformer por tres filas de pesos afines de 2.048 dimensiones, una por direccion de respuesta (neutral, plus, minus). El resultado es un scorer que devuelve margenes brutos A menos B, no probabilidades ni texto generado.

El entrenamiento consiste en calibracion direccional contra intervenciones del donante nativo, con una semilla de calibracion (62028810) distinta de la semilla de evaluacion (62028811). La evaluacion se hizo en tres rondas con Fast-3 y 54 lecturas logicas por comparacion muestreada. La precision swap-corrected en held-out del candidato fuente antes de la adaptacion direccional fue del 82,03125%. La concordancia de signo en contraste direccional emparejado nativo frente a afin fue del 71,94% (+) y 73,47% (-), y la concordancia claro frente a cifrado fue del 100%.

## Capacidades

- Scoring de decisiones binarias o de tres direcciones mediante margenes A menos B sobre features proyectadas de 2.048 dimensiones.
- Evaluacion bajo cifrado homomorfico CKKS con OpenFHE (8.192 slots, seguridad clasica de 128 bits, profundidad 5, bloque de 2.048 elementos).
- Coincidencia exacta entre inferencia en claro y cifrada en las trayectorias evaluadas (distancia 0, cero diferencias de accion).
- No es un modelo de generacion de texto ni de chat.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido habitual.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de decisiones bajo cifrado en investigacion de privacidad: el worker `live_he.py` permite puntuar peticiones cifradas con CKKS y devolver margenes descifrados, util para estudiar protocolos de inferencia privada sobre modelos pequenos sin exponer las features al servidor.
- Comparacion de fidelidad nativo frente a afin: el par de artefactos (`model.npz` y `source-candidate.npz`) permite medir cuanto se desvia la aproximacion afin respecto al Qwen3-0.6B donante en contraste direccional emparejado.
- Prototipado de scoring ligero en entornos con recursos muy limitados: al no ejecutar capas transformer, el coste de inferencia en claro es de 108,05 s por campana de tres rondas frente a 334,97 s del modelo nativo.
- Auditoria reproducible de releases: el repositorio incluye `SHA256_MANIFEST.json`, `release.json` con la revision upstream fijada y scripts de inferencia, reescritura y calibracion direccional, lo que facilita la verificacion independiente.
- Experimentos de compresion de modelos: sirve como caso de estudio de destilacion estructural extrema (de un transformer de 0,6B a 6.147 coeficientes afinados) manteniendo una proyeccion publica fija.
- Docencia e investigacion sobre cifrado homomorfico aplicado a IA: el pipeline completo (cliente que proyecta features, worker que evalua bajo CKKS, verificacion de hashes y secuencia) es un ejemplo concreto y acotado de integracion HE con un modelo de lenguaje.

## Benchmarks y rendimiento

| Medida | Resultado |
|---|---:|
| Precision swap-corrected en held-out del candidato fuente (antes de adaptacion direccional) | 82,03125% |
| Coeficientes afinados (tres brazos de 2.048 dimensiones con bias) | 6.147 |
| Coeficientes de proyeccion publica | 131.072 |
| Lecturas cifradas en vivo | 2.322 |
| Diferencias de accion: Qwen nativo frente a afin adaptado | 1 |
| Diferencias de accion: afin en claro frente a afin cifrado | 0 |
| Distancia de trayectoria claro frente a cifrado | 0 |
| Error numerico maximo absoluto CKKS | 7,55e-9 |
| Campana nativa Qwen de tres rondas | 334,97 s |
| Campana afin en claro | 108,05 s |
| Campana afin cifrada | 441,95 s |
| Ralentizacion cifrada frente a Qwen original | 1,32x |
| Ralentizacion cifrada frente a afin en claro | 4,09x |
| Concordancia de signo en contraste direccional emparejado nativo frente a afin (+) | 71,94% |
| Concordancia de signo en contraste direccional emparejado nativo frente a afin (-) | 73,47% |
| Concordancia claro frente a cifrado | 100% |

Los tiempos excluyen la calibracion offline y son especificos del entorno de prueba. Los signos de margen nativo frente a afin coincidieron en los prompts compartidos evaluados, lo que por si solo no establece fidelidad de preferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto publicado no contiene pesos de transformer; requiere descargar el checkpoint Qwen3-0.6B solo para su tabla de embeddings y proyeccion.
- GPU recomendadas: no disponibles. El cuello de botella real es la evaluacion CKKS en CPU con OpenFHE, no la inferencia neuronal.
- Cabe en GPU consumer: no aplica en el sentido habitual; el modelo afin ocupa kilobytes en disco y el checkpoint base Qwen3-0.6B cabe en cualquier GPU consumer con unos pocos GB de VRAM.
- Opciones de despliegue: scripts propios (`inference.py`, `live_he.py`) con NumPy, Hugging Face Hub, PyTorch, safetensors y Transformers; entorno OpenFHE compatible para el worker cifrado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: campana completa de tres rondas en 108,05 s en claro, 441,95 s cifrado y 334,97 s con Qwen nativo, en el entorno de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoJev-HE-Affine (NJHE10J2) | 6.147 coeficientes afinados mas 131.072 de proyeccion | No disponible | Scorer afin con inferencia CKKS | Apache-2.0 | Hugging Face, release fijada `njhe10j2-affine-20261215` |
| Qwen3-0.6B | 0,6B | No disponible en la informacion | Transformer generativo | Apache-2.0 | Hugging Face |
| NanoJev-CLEF | No disponible | No disponible | Release de investigacion relacionada del mismo autor | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas de scoring cifrado en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de generacion de texto ni un sustituto del champion de NanoJev-CLEF; el autor lo describe explicitamente como release de investigacion.
- El candidato fuente no supero su puerta completa de cualificacion y el artefacto adaptado no se ha revalidado sobre ese benchmark.
- La concordancia de signo direccional nativo frente a afin es del 71,94% (+) y 73,47% (-), no del 100%; la coincidencia de signos de margen en prompts compartidos no garantiza fidelidad de preferencia.
- La API devuelve margenes brutos A menos B, no probabilidades ni recomendaciones certificadas; prompts arbitrarios no estan cualificados.
- El worker HE es un proceso local de investigacion con claves colocadas, no una frontera de privacidad distribuida ni un servicio remoto con protocolo de distribucion de claves.
- Los resultados de juego y cifrado son experimentales; no constituyen certificacion de seguridad ni admision a produccion.
- Los tiempos son especificos del entorno de prueba y excluyen la calibracion offline.
- El repositorio no republica el modelo fuente, el tokenizer ni los embeddings publicos; es necesario descargar Qwen3-0.6B en la revision fijada.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de generacion de texto, pero el scorer puede producir margenes no calibrados fuera del contrato de emparejamiento, fase, escala y composicion de decision del juego nativo.
- Licencia Apache-2.0 heredada de Qwen3-0.6B; revisar `LICENSE` y `release.json` para los terminos exactos de la obra derivada.

## Enlaces

- Hugging Face: https://huggingface.co/johnrraymond/NanoJev-HE-Affine
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Release relacionada: https://huggingface.co/johnrraymond/NanoJev-CLEF
