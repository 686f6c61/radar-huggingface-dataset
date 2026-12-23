# Lucasgitguy-co/spot-snake-d1-3B-v0.1

## Resumen

Spot Snake d1-3B v0.1 es un ajuste fino (post-entrenamiento) del modelo base LiquidAI/d1-3B realizado por Lucasgitguy-co para un caso de uso muy concreto: elegir movimientos en el juego Spot's Biscuit Snake, un clon de la serpiente. El modelo no genera texto libre ni razona de forma general: recibe el estado del tablero junto con la lista de movimientos seguros que el propio juego ya ha validado y los ordena (ranking) para que el agente seleccione el mejor. Se entrenó sobre el conjunto de datos Spot Snake Decisions v0.1, generado a partir de un profesor heurístico que prioriza el movimiento que deja más espacio libre en el tablero.

La relevancia de esta ficha es acotada y debe entenderse como tal: se trata de un modelo experimental de investigación, con 441 descargas y sin métricas de rendimiento en partida (ni puntuación, ni tasa de victoria, ni latencia). Su valor está en demostrar un flujo completo de ajuste fino de un modelo LiquidAI de 3B con adaptador de rango 8, fusión de pesos y exportación a GGUF, más que en ofrecer una capacidad generalista. La arquitectura subyacente es la del modelo d1 de LiquidAI (familia LFM2/LFM2-VL), con torre de visión que el entrenamiento no modificó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/d1-3B (familia lfm2_vl, con torre de visión) |
| Parametros totales | No disponible verificado (el nombre indica 3B; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors), F16 GGUF, Q4_K_M GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | lvw-license-snake-1.0 (LFM Open License v1.0 + Apache-2.0 para contribuciones nuevas) |
| Formato de pesos | safetensors (bf16), GGUF (F16 y Q4_K_M), adaptador rango 8 en formato propio (no PEFT) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B fijado en el commit `051bcc464b` y se ajusta mediante un adaptador de rango 8 en formato personalizado (no PEFT). El entrenamiento se hizo sobre el dataset Lucasgitguy-co/spot-snake-decisions-v0.1, donde cada ejemplo contiene el estado del juego y la lista de movimientos seguros, y el objetivo es reproducir la decisión de un profesor heurístico que elige el movimiento que deja más espacio abierto. El proceso se describe en los directorios `training/` y `calibration/` del repositorio, y el ajuste se realizó en dos épocas.

Un detalle operativo relevante: el primer guardado completo se quedó sin espacio en disco, por lo que los pesos publicados se reconstruyeron fusionando el adaptador entrenado en el modelo base fijado, sin reentrenar. El archivo `recovery.json` documenta el procedimiento. La torre de visión no se modificó durante el entrenamiento; para usar la parte multimodal hay que tomar el proyector `mmproj-d1-3B-F16.gguf` de LiquidAI/d1-3B-GGUF, y el autor advierte de que la versión fijada de llama.cpp no puede convertir el proyector de esta variante (no probado).

## Capacidades

- Ranking de movimientos: dada una pregunta de elección y un estado del juego, ordena los movimientos que el juego ya marca como seguros.
- Integración con el bucle del juego: funciona como componente de decisión dentro de Spot's Biscuit Snake, no como generador de texto libre.
- Soporte conversacional declarado en los tags (`conversational`), aunque el uso documentado es el ranking.
- Capacidad multimodal heredada del modelo base (torre de visión intacta), sujeta a la advertencia sobre el proyector GGUF.
- Tool calling / function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Multilingüe: no; el modelo declara únicamente inglés.

## Casos de uso

- Agente de juego en Spot's Biscuit Snake: el modelo recibe el estado del tablero y la lista de movimientos seguros y devuelve el ranking; el juego conserva sus comprobaciones de colisión y elige el primero de la lista. Es el uso para el que fue entrenado.
- Servidor local de partida: con `scripts/serve.py` se levanta el juego en `http://127.0.0.1:8000` usando los pesos safetensors, útil para probar el agente sin depender de la nube.
- Despliegue ligero con llama.cpp: el GGUF Q4_K_M se sirve con `llama-server` en el puerto 8099 y se consulta con `POST /v1/systemone`, lo que permite ejecutar el agente en hardware modesto.
- Evaluación de pipelines de decisión: el modelo sirve como caso de estudio para medir acuerdo con un profesor heurístico (99,82% en el conjunto de test de 1.708 filas) antes de sustituir la heurística por un agente aprendido.
- Generación de datos sintéticos de decisiones: combinado con el generador del dataset, puede etiquetar estados de tablero adicionales para ampliar el conjunto de entrenamiento.
- Verificación de cuantizaciones: los scripts `scripts/verify_gguf.py` permiten comprobar que F16 y Q4_K_M eligen el mismo movimiento que los safetensors (100% en un subconjunto de 32 filas), un control útil en pipelines de exportación.
- Base para experimentos de ajuste fino: el repositorio incluye el adaptador y las instrucciones de reentrenamiento, por lo que sirve como plantilla para adaptar d1-3B a otras tareas de ranking con profesor heurístico.

## Benchmarks y rendimiento

Las únicas métricas publicadas miden el acuerdo con el profesor heurístico, no la calidad de juego. El autor indica explícitamente que no se han medido puntuación, tasa de victoria ni velocidad.

| Comprobación | Acuerdo con el profesor |
|---|---|
| Modelo base, validación | 97,82% (1.785 filas) |
| Mejor de 2 épocas, validación | 99,61% (1.785 filas) |
| Checkpoint seleccionado, test reservado | 99,82% (1.708 filas) |
| Archivos guardados recargados, subconjunto de test | 100,00% (32 filas) |
| model-f16.gguf, mismo movimiento que safetensors | 100,00% (32 filas) |
| model-Q4_K_M.gguf, mismo movimiento que safetensors | 100,00% (32 filas) |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 13,3 GB e incluye pesos bf16, adaptador y dos GGUF; el autor advierte de que no se debe inferir el tamaño a partir del nombre.
- GPU recomendadas: no disponibles en la documentación. Por el formato bf16 y el tamaño del repo, el despliegue en GPU requiere capacidad suficiente para los pesos completos más el proyector de visión.
- GPU de consumo: no confirmado. La variante Q4_K_M en GGUF está pensada para llama.cpp y es la opción razonable en equipos con poca VRAM, pero no hay cifras publicadas.
- Opciones de despliegue: transformers (>=5.22,<6) con `trust_remote_code=True` usando el código d1 incluido en el repo; llama.cpp en revisión `1b6935b` o posterior para los GGUF; `scripts/serve.py` para el servidor local del juego.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spot Snake d1-3B v0.1 | ~3B (no verificado) | No disponible | Ranking de movimientos en un juego concreto | lvw-license-snake-1.0 | Hugging Face, 441 descargas |
| LiquidAI/d1-3B (base) | ~3B | No disponible | Modelo multimodal generalista | LFM Open License v1.0 | Hugging Face |
| Heurística del profesor | No aplica | No aplica | Regla que maximiza espacio libre | La del proyecto spot-snake | Código en GitHub |

La comparación con otros modelos de la misma categoría (agentes de juego) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo ordena movimientos que el juego ya marca como seguros; hay que mantener las comprobaciones de colisión del juego.
- El profesor es una heurística, no un jugador óptimo; igualarlo es el objetivo declarado, no superarlo.
- Las puntuaciones de confianza no están calibradas después del entrenamiento.
- No se han medido puntuación, tasa de victoria ni velocidad en partida.
- El modelo declara únicamente inglés y no tiene capacidades multilingües documentadas.
- Licencia restrictiva: la LFM Open License v1.0 cubre el modelo en su conjunto (con su límite de uso comercial por derivar de pesos de Liquid AI) y Apache-2.0 cubre las contribuciones nuevas; no es posible relicenciarlo como MIT o Apache-2.0 puro.
- El proyector de visión GGUF no se puede convertir con la versión fijada de llama.cpp (no probado) y la torre de visión no se entrenó.
- Los pesos publicados se reconstruyeron fusionando el adaptador tras un fallo de disco, no mediante un guardado directo.
- Riesgo de alucinación no evaluado; el uso previsto es de ranking acotado, no de generación abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-d1-3B-v0.1
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- GGUF del modelo base: https://huggingface.co/LiquidAI/d1-3B-GGUF
- Dataset: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.1
- Colección Spot Snake: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Juego Spot's Biscuit Snake: https://github.com/Gitguy268/spot-snake
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Informe técnico y citas: docs/paper.md, docs/paper.pdf y docs/citation.bib dentro del repositorio del modelo
