# kagioneko/tiny-lm-growth

## Resumen

tiny-lm-growth (ちびLM 3匹) es un conjunto de tres modelos de lenguaje de escala minima (entre 5,84 y 6,09 millones de parametros) desarrollados por el usuario kagioneko, entrenados exclusivamente sobre texto en japones de la biblioteca digital Aozora Bunko (obras de dominio publico de Natsume Soseki, Miyazawa Kenji y Akutagawa Ryunosuke). El objetivo no es la generacion de texto practica, sino la experimentacion didactica: comparar arquitecturas (Transformer frente a minGRU) a escala de juguete y sobre un corpus cerrado y bien delimitado.

El modelo opera a nivel de caracter (character-level), con un vocabulario de 4.190 simbolos (4.189 caracteres mas `<unk>`), y una ventana de contexto de 128 unidades. Dos de las variantes usan tokenizacion por "unidades" (hasta 2 caracteres, 4.490 simbolos) mediante 300 fusiones tipo BPE, mientras que la tercera trabaja caracter a caracter. Todo el entrenamiento se realizo en CPU.

Su relevancia actual es metodologica: sirve como banco de pruebas reproducible para estudiar el efecto de la tokenizacion y de la arquitectura recurrente lineal (minGRU) frente a la atencion completa, con una metrica objetiva (bits/char) y un split de test estricto. No es un modelo apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (Transformer decoder-only) en `char_gpt` y `unit_gpt`; minGRU (RNN lineal, Feng et al. 2024) con token shift en `unit_mingru` |
| Parametros totales | 5,84 M (`char_gpt`), 5,92 M (`unit_gpt`), 6,09 M (`unit_mingru`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres (`char_gpt`) / 128 unidades (`unit_gpt`, `unit_mingru`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, pensados para CPU en precision nativa) |
| Idiomas soportados | japones (registro literario Meiji-Taisho) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | safetensors (`model.safetensors`), configuracion en `config.json` |

## Arquitectura y entrenamiento

Las tres variantes comparten escala (~6 M de parametros) pero difieren en dos ejes. `char_gpt` es un Transformer decoder-only de 6 capas, dimension de modelo 256 y 8 cabezas de atencion, con vocabulario de 4.190 caracteres y contexto de 128 caracteres. `unit_gpt` replica exactamente esa forma pero sobre un vocabulario de 4.490 unidades generadas por 300 fusiones (cada unidad es un caracter o un par de caracteres), con contexto de 128 unidades. `unit_mingru` sustituye la atencion por una pila de 6 capas minGRU con token shift, eliminando el mecanismo de atencion cuadratica.

El corpus de entrenamiento son 269 obras de Aozora Bunko (aproximadamente 4,24 millones de caracteres) de tres autores; el test son 33 obras separadas (unos 320.000 caracteres) nunca vistas. `char_gpt` y `unit_gpt` se entrenaron 48.000 pasos; `unit_mingru`, 24.000. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo de modelado de lenguaje puro. La innovacion destacable es la comparacion controlada entre atencion y recurrencia lineal a igualdad de escala y datos, y el uso de la metrica bits/char calculada con ventana deslizante de 128 y recuento por posicion (`tinylm_core.bits_per_char`). Los pesos de salida comparten la matriz de embedding de entrada (weight tying).

## Capacidades

- Generacion de texto a nivel de caracter/unidad en japones, con temperatura y semilla configurables.
- Continuacion de texto con estilo literario japones de finales del siglo XIX y principios del XX.
- Calculo de perplejidad en bits por caracter sobre texto arbitrario (utilidad de evaluacion integrada).
- Modelado de lenguaje autoregresivo basico; no hay razonamiento, matematicas ni codigo entrenados de forma explicita.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin vision, audio ni modo de pensamiento.
- Multilingue: no; solo japones (con degradacion severa en moderno, ingles o simbolos).

## Casos de uso

- Docencia sobre tokenizacion: comparar `char_gpt` y `unit_gpt` permite mostrar empiricamente como la tokenizacion por unidades afecta a la perplejidad por caracter sobre un mismo corpus.
- Investigacion en arquitecturas recurrentes lineales: `unit_mingru` sirve como referencia reproducible para validar implementaciones de minGRU frente a atencion completa a escala de juguete.
- Banco de pruebas de infraestructura de inferencia: con ~6 M de parametros y ejecucion en CPU, es idoneo para testear pipelines de carga de safetensors, generacion y metricas sin coste de GPU.
- Analisis estilometrico de literatura japonesa: el modelo, entrenado solo con tres autores, puede usarse para estudiar como captura rasgos de registro y vocabulario de epoca.
- Demostraciones educativas en navegador o entornos sin GPU: el Space asociado (`tiny-lm-play`) permite interactuar con el modelo sin infraestructura.
- Evaluacion de tecnicas de compresion/modelado de lenguaje: la metrica bits/char sobre un test fijo permite medir mejoras de codificacion de texto japones.

## Benchmarks y rendimiento

| Modelo | Parametros | Test bits/char (menor es mejor) |
|---|---|---|
| `char_gpt` | 5,84 M | 4,139 |
| `unit_gpt` | 5,92 M | 4,191 |
| `unit_mingru` | 6,09 M | 4,195 |
| Qwen2.5-0.5B (referencia, sin ajuste) | ~500 M | 4,045 |

Los valores son bits por caracter sobre el test de 33 obras (~320.000 caracteres). La comparacion con Qwen2.5-0.5B no es equitativa: el modelo pequeno se entreno solo con los autores del test (ventaja), mientras que Aozora Bunko probablemente forma parte del preentrenamiento de Qwen (ventaja para este ultimo). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con unos pocos cientos de MB de RAM (repo de 0,1 GB).
- GPU recomendadas: ninguna necesaria; cualquier GPU consumer (incluso integrada) puede ejecutarlo.
- Cabe en cualquier GPU consumer y en CPU de forma holgada.
- Despliegue: el autor proporciona `tinylm_core.py` (PyTorch + safetensors + numpy + huggingface_hub; probado con torch 2.5.1 y safetensors 0.4.5). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; por escala (~6 M de parametros, contexto 128) la generacion es practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-lm-growth (`char_gpt`) | 5,84 M | 128 caracteres | Transformer character-level, japones | MIT | Hugging Face |
| tiny-lm-growth (`unit_mingru`) | 6,09 M | 128 unidades | minGRU, japones | MIT | Hugging Face |
| Qwen2.5-0.5B | ~500 M | 32.768 tokens (tipico) | Transformer decoder-only multilingue | Apache 2.0 | Hugging Face |
| Modelos GPT de juguete tipo nanoGPT | variable (~10 M) | variable | Transformer character-level | MIT | Repos publicos |

La comparativa es de categoria, no de rendimiento: Qwen2.5-0.5B es ~85 veces mayor y multilingue, mientras que tiny-lm-growth esta especializado en un corpus cerrado de tres autores. No se dispone de datos de benchmarks comparables mas alla de bits/char.

## Limitaciones y advertencias

- No apto para generacion de texto practica: el propio autor lo declara como modelo de investigacion y entretenimiento.
- Los caracteres que aparecen menos de dos veces en entrenamiento se mapean a `<unk>` (se muestran como □), lo que degrada el japones moderno, el ingles y los textos con muchos simbolos.
- Sesgo de epoca: el registro imita el japones Meiji-Taisho e incluye expresiones hoy consideradas inapropiadas.
- Riesgo alto de alucinacion y de texto incoherente; no ha pasado por RLHF ni ajuste por instrucciones.
- Entrenamiento con una sola semilla por variante: los resultados pueden no ser robustos frente a variacion aleatoria.
- Ventana de contexto muy corta (128 unidades), insuficiente para documentos o conversaciones multi-turno.
- Licencia MIT permite uso comercial del codigo y los pesos, pero el corpus de Aozora Bunko usado esta libre de derechos; aun asi, el modelo no es adecuado para produccion.
- No hay soporte de cuantizacion ni integracion con runtimes de alto rendimiento documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kagioneko/tiny-lm-growth
- Demo (Space): https://huggingface.co/spaces/kagioneko/tiny-lm-play
- Repositorio de codigo y experimentos: https://github.com/kagioneko/tiny-lm-growth
- Aozora Bunko (corpus): https://www.aozora.gr.jp/
- Paper de minGRU (Feng et al. 2024): no disponible en la informacion proporcionada
- Paper de Qwen2.5 (referencia comparativa): no disponible en la informacion proporcionada
