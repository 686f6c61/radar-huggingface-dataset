# ianaldenjones/physics-you-cant-delete

## Resumen

Physics You Can't Delete es una coleccion de pequenos modelos transformer de video (6-13 millones de parametros) entrenados desde cero por el autor independiente ianaldenjones sobre un mundo 2D sintetico en el que unas bolas se desplazan y desaparecen detras de pantallas. El objetivo no es la generacion de video de alta calidad, sino el estudio de interpretabilidad: entender que reglas fisicas intuitivas aprende un modelo segun los datos con los que se le entrena. Cada variante del mundo cambia una unica regla fisica (la bola reaparece por el mismo lado, reaparece por la pantalla opuesta o desaparece definitivamente), y esa es la unica diferencia entre los conjuntos de entrenamiento.

El trabajo conecta con la literatura de fisica intuitiva en recien nacidos (los pollitos de Wood's lab y el experimento de la pantalla con dos ubicaciones) y con la investigacion sobre permanencia de objeto en modelos. La aportacion principal es metodologica: mediante controles emparejados por semilla, sondas de interpretabilidad y variantes de atencion (completa, local, con memoria), el autor muestra que la permanencia de objeto en estos modelos es un mecanismo de recuperacion (retrieval) y no de mantenimiento, que la funcion de perdida no distingue entre modelos con y sin permanencia, y que el modelo aprende probabilidades estadisticas en lugar de reglas simbolicas.

Es relevante ahora porque ofrece un banco de pruebas reproducible, ligero y de licencia MIT para estudiar como los datos moldean el razonamiento fisico en transformers, un tema central en la evaluacion de world models y en los debates sobre interpretabilidad mecanicista. No es un modelo de produccion: es un artefacto de investigacion con pesos publicos y codigo del simulador incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT) sobre tokens de video; variantes con atencion local y `MemoryGPT` con slots de memoria |
| Parametros totales | 6-13 millones (6 capas, d=256 por defecto; 12 capas en `deep_*`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 257 tokens por fotograma de 64x64 (parches 4x4, vocabulario de 2.048 tokens); ventana de entrenamiento de 16 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de video, sin capacidad de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `ckpt.pt` (PyTorch `state_dict`), `config.json`, `train_args.json`, tokenizador `tok_p4.npz` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only tipo GPT que opera sobre una secuencia de tokens de video. El tokenizador `tok_p4.npz` divide cada fotograma de 64x64 en parches de 4x4, produciendo 257 tokens por fotograma con un vocabulario de 2.048 tokens. La configuracion por defecto son 6 capas con dimension 256; la variante `deep_normal` usa 12 capas. Existen tres familias de atencion: atencion completa (modelos `normal`, `teleport`, `vanish` y `mix_*`), atencion local (cada token ve los ultimos 3 fotogramas en `local_*`, 5 en `wide_*`) y `MemoryGPT`, que lee el video en bloques de 2 fotogramas que solo pueden comunicarse a traves de 16 slots de memoria portados entre bloques.

Todos los modelos se entrenan durante 30.000 pasos con 16 ventanas de 16 fotogramas por paso (aproximadamente 2.000 millones de tokens) sobre 20.000 clips generados por el simulador `src/worldgen/`. Los datos son completamente sinteticos y cada mundo cambia una sola regla fisica respecto al mundo `normal`. No se documenta RLHF, DPO ni ajuste por preferencias; el entrenamiento es de modelado autoregresivo puro. La innovacion tecnica destacable no esta en la arquitectura sino en el diseno experimental: controles emparejados por semilla (clips identicos hasta la edicion), sondas de interpretabilidad y "attention knockout" para localizar el mecanismo de permanencia.

## Capacidades

- Prediccion de video autoregresiva en un mundo 2D sintetico de bolas y pantallas.
- Generacion de fotogramas futuros condicionada al pasado (imaginacion del desenlace tras ocultarse una bola).
- Permanencia de objeto aprendida segun la regla del mundo de entrenamiento (`normal`, `teleport`, `vanish`).
- Razonamiento fisico implicito: extrapolacion de trayectorias, caida bajo gravedad y velocidades laterales.
- Modelado de probabilidades: los modelos `mix_<p>` aprenden la frecuencia de teletransporte como una preferencia calibrada (1,84 x log((1-p)/p), R2 = 0,993 para p entre 1 % y 50 %).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: variantes con memoria explicita (`memory_*`), atencion local (`local_*`, `wide_*`, `deep_*`) y sondas de interpretabilidad incluidas en `src/worldgen/`.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar los modelos y las sondas incluidas para estudiar donde y como se representa la permanencia de objeto en un transformer, con controles emparejados por semilla que aislan el efecto de los datos.
- Estudio de fisica intuitiva en aprendices artificiales: comparar el comportamiento de `normal`, `teleport` y `vanish` con los resultados de psicologia del desarrollo (pollitos de Wood's lab) para discutir que sesgos son innatos y cuales aprendidos.
- Docencia y divulgacion: el repositorio incluye `generate_example.py`, que descarga los pesos y genera el GIF comparativo de los tres modelos, util para explicar world models y prediccion de video en un aula.
- Pruebas de metodologia experimental: servir como plantilla para disenar experimentos con datos sinteticos donde una unica variable cambia entre condiciones, incluyendo analisis de dose-response (`mix_<p>`) y huecos de conocimiento (`gravity_novx`, `gravity_floor0.2`, `gravity_floor0.4`).
- Desarrollo de tecnicas de memoria en transformers: la variante `MemoryGPT` con 16 slots demuestra que un cuello de botella de memoria explicita mejora el mantenimiento de la ubicacion a menor perdida, un resultado trasladable al diseno de arquitecturas con memoria.
- Analisis de calibracion estadistica: los modelos `mix_<p>` permiten estudiar como un modelo pasa de aprender una regla determinista a aprender una distribucion de probabilidad, con un suelo observado por debajo del 1 %.
- Reproduccion de experimentos de atencion: las variantes `local_*`, `wide_*` y `deep_*` permiten medir el efecto del alcance y la profundidad de la atencion sobre la representacion del "cuando" frente al "donde".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados reportados son metricas de interpretabilidad en nats y tasas de acierto sobre el mundo sintetico:

| Metrica | Resultado |
|---|---|
| Sorpresa del modelo `teleport` ante retorno por el mismo lado | -10,3 +/- 1,1 nats (3 semillas) |
| Sorpresa del modelo `teleport` ante existencia del objeto oculto | +32,8 +/- 1,2 nats |
| Permanencia en modelo `vanish` | +0,36 +/- 0,03 (3 semillas) |
| Ajuste de la preferencia en `mix_<p>` | 1,84 x log((1-p)/p), R2 = 0,993 |
| Suelo de deteccion de probabilidad | por debajo de ~1 % (0,1 % y 0,01 % indistinguibles) |
| Permanencia en `memory_normal` (longitudes de ocultacion) | +16,8 |
| Permanencia en `memory_teleport` | -10,6 |
| Perdida de validacion | identica con y sin permanencia |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en punto flotante de 32 bits para los modelos de 6-13 millones de parametros; el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoria de CPU; el cuello de botella es la generacion de video, no la memoria.
- Opciones de despliegue: PyTorch nativo con `generate_example.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo no es de lenguaje y usa una arquitectura y tokenizador propios).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Physics You Can't Delete | 6-13 M | 16 fotogramas x 257 tokens | Prediccion de video sintetico / interpretabilidad | MIT | Pesos y codigo en HF |
| Genie / world models de gran escala | no disponible | no disponible | World models generativos | no disponible | no disponible en esta busqueda |
| VideoGPT y similares | no disponible | no disponible | Prediccion de video | no disponible | no disponible en esta busqueda |

No se dispone de datos verificados de modelos comparables de la misma categoria en la informacion proporcionada; la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelos diminutos entrenados exclusivamente en un mundo 2D sintetico; no generalizan a video real ni a fisica del mundo real.
- El propio autor advierte que nada de lo observado es una afirmacion sobre modelos de video grandes ni sobre pollitos; la comparacion es sobre que pueden ensenar los datos.
- La funcion de perdida no distingue entre modelos con y sin permanencia, por lo que la perdida de validacion no es un indicador fiable de razonamiento fisico.
- Las semillas son 2-3 para los modelos principales y 1 para las variantes de atencion local, lo que limita la robustez estadistica de esos resultados.
- El modelo aprende probabilidades estadisticas y no reglas simbolicas; el conocimiento es "case-based" y no separable en componentes, como muestra `gravity_novx`.
- No hay capacidades de lenguaje, tool calling ni agentes; no es apto para tareas de NLP.
- Riesgo de alucinacion: en el contexto del mundo sintetico, el modelo puede generar desenlaces fisicamente imposibles si se le consulta fuera de la distribucion de entrenamiento.
- Sesgos conocidos: los derivados de la regla fisica del mundo de entrenamiento (por ejemplo, `vanish` no desarrolla permanencia).
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianaldenjones/physics-you-cant-delete
- Sitio del proyecto con hallazgos y playground: https://physics-you-cant-delete.vercel.app
- Repositorio de codigo del simulador: incluido en `src/worldgen/` dentro del propio repositorio de Hugging Face
- Paper: no disponible
- Blog adicional: no disponible
- Demo: playground en el sitio del proyecto
