# manyuan97/SPAR-9B-RL-LIBERO-Fast

## Resumen

SPAR-9B-RL-LIBERO-Fast es un checkpoint de robotica de la familia SPAR, desarrollado por Meituan Robotics (autoria: Manyuan Zhang y colaboradores) y publicado por el usuario de Hugging Face manyuan97. Se trata de un modelo de vision-lenguaje-accion (VLA) obtenido por post-entrenamiento del backbone Qwen3.5-9B, que resuelve el problema del control nativo de robots directamente desde un modelo fundacional: en lugar de anadir cabezas de accion o modificar el vocabulario, el modelo emite comandos de control como JSON en el espacio de tokens original de Qwen3.5.

El checkpoint corresponde a la etapa 3 del ciclo de vida SPAR: RL online multi-turno sobre el entorno LIBERO, en la variante 0-CoT Fast. Genera la accion de forma reactiva (sin cadena de razonamiento) mediante un bloque de etiquetas think vacio seguido de un JSON con el delta del efector final (ΔEEF). Con 9.409.813.744 parametros totales y un repositorio de 18,8 GB en safetensors, esta pensado para despliegue en tiempo real.

Su relevancia actual reside en que combina un rendimiento casi saturado en LIBERO (99,50% en LIBERO-2000) con una latencia de 92,0 ms P50 a mas de 10 Hz en una unica GPU de consumo (RTX 5090D, 7,8 GiB), preservando ademas capacidad general de VLM (72,84% en un suite de 16 benchmarks). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (24 capas Gated DeltaNet + 8 capas de atencion completa); backbone sin modificar, sin cabezas de accion |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor de `--max-model-len` en el ejemplo de servicio con vLLM) |
| Tipos de cuantizacion | no disponible (el ejemplo de despliegue usa `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-9B sin modificar: 24 capas Gated DeltaNet combinadas con 8 capas de atencion completa, sin cabezas de accion adicionales ni cirugia de vocabulario. La salida de control se emite en el espacio de tokens nativo de Qwen3.5 como un objeto JSON con el delta del efector final (ΔEEF). El modo de control es 0-CoT Fast: un bloque de etiquetas think vacio seguido de la accion directa, lo que elimina la generacion de razonamiento intermedio para minimizar latencia.

El entrenamiento corresponde a la etapa 3 del pipeline SPAR: RL online multi-turno sobre LIBERO, partiendo del checkpoint SPAR-9B-CoSFT, con anclaje KL (`beta_KL = 0.01`). El articulo de referencia es "SPAR: Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment" (Zhang et al., 2026). Un detalle tecnico relevante para reproducir la inferencia: en modo Fast hay que hacer prefill hasta los dos puntos de apertura de la coordenada (funcion `build_bpe_safe_json_prefill` del modulo `spar.protocol`) sin espacios finales, para que la tokenizacion BPE de numeros negativos coincida con la del entrenamiento.

## Capacidades

- Control nativo de robot: genera acciones ΔEEF en formato JSON directamente desde observaciones de imagen y texto, sin cabezas especializadas.
- Vision-lenguaje: mantiene capacidad general de VLM (evaluado en un suite de 16 benchmarks con 59.214 muestras).
- Modo 0-CoT Fast: inferencia reactiva sin cadena de razonamiento, orientada a control en tiempo real (>10 Hz).
- Razonamiento multi-turno: entrenado con RL online multi-turno sobre LIBERO.
- Entrada image-text-to-text: pipeline declarado como `image-text-to-text`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes genericos multi-step: no disponible en la informacion proporcionada (el enfoque es robot-use agent).
- Capacidades multilingues: no disponible.
- Otras capacidades especiales (audio, thinking extendido): no disponible.

## Casos de uso

- Manipulacion robotica en laboratorio con LIBERO: el modelo puede ejecutarse en bucle cerrado sobre las tareas Spatial, Object, Goal y Long, donde obtiene entre 98,6% y 100,0% de exito, gracias a su entrenamiento especifico en ese entorno.
- Despliegue en tiempo real sobre hardware de consumo: con 92,0 ms P50 y 7,8 GiB en una RTX 5090D, es adecuado para prototipos de robotica en un solo equipo sin cluster.
- Generalizacion ante perturbaciones: con 89,21% en LIBERO-Plus (7 perturbaciones OOD) y 79,15% en LIBERO-Pro, sirve para escenarios con cambios de iluminacion, texturas o posiciones no vistos en entrenamiento.
- Investigacion en VLA nativos: al no modificar el backbone ni el vocabulario, permite estudiar como un modelo fundacional aprende control sin cabezas de accion, reutilizando el stack de transformers y vLLM.
- Servicio via vLLM: el ejemplo oficial (`vllm serve ... --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) permite montar un endpoint compatible con la API de OpenAI para integrar el modelo en pipelines de evaluacion propios.
- Evaluacion comparativa de politicas roboticas: el repositorio incluye scripts de evaluacion en bucle cerrado (`examples/eval/eval_libero.sh`) utiles para comparar contra otras politicas como pi-0.5.
- Preservacion de tareas VLM generales: su 72,84% en el suite de 16 benchmarks (+4,68 pp sobre la base) permite reutilizar el mismo checkpoint para tareas de percepcion y respuesta visual sin un segundo modelo.

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-RL-LIBERO-Fast |
|---|---|
| LIBERO-2000 Overall | 99,50% (1.990 / 2.000) |
| LIBERO Spatial | 99,6% |
| LIBERO Object | 100,0% |
| LIBERO Goal | 99,8% |
| LIBERO Long | 98,6% |
| LIBERO-Plus (7 perturbaciones OOD) | 89,21% |
| LIBERO-Pro (4 perturbaciones OOD) | 79,15% (+25,9 pp vs. pi-0.5) |
| Suite VLM de 16 benchmarks (59.214 muestras) | 72,84% (+4,68 pp vs. base) |
| Latencia en RTX 5090D (LIBERO, 2 camaras) | 92,0 ms P50 (>10 Hz) |

## Requisitos de hardware

- VRAM estimada: 7,8 GiB en bfloat16 sobre RTX 5090D segun la model card para el modo de servicio indicado; el repositorio completo pesa 18,8 GB en safetensors.
- GPU recomendadas: RTX 5090D (referencia oficial del despliegue en tiempo real); para otras GPU no se aportan datos.
- Cabe en GPU de consumo: si, al menos en RTX 5090D segun la informacion disponible.
- Opciones de despliegue: vLLM (ejemplo oficial con `--dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) y el stack de servicio para una sola GPU del repositorio SPAR; llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: 92,0 ms P50 (>10 Hz) en RTX 5090D con configuracion de dos camaras LIBERO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-RL-LIBERO-Fast | 9,41 B | 32.768 tokens | LIBERO-2000 99,50%; LIBERO-Pro 79,15% | Apache 2.0 | Hugging Face |
| pi-0.5 | no disponible | no disponible | LIBERO-Pro 53,25% (inferido de +25,9 pp) | no disponible | no disponible |
| Qwen3.5-9B (base) | 9 B (aproximado) | no disponible | Suite VLM 68,16% (inferido de +4,68 pp) | no disponible | Hugging Face |

Los datos de pi-0.5 y de Qwen3.5-9B se derivan de las diferencias reportadas en la model card; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en control robotico LIBERO y en el formato JSON ΔEEF; su uso fuera de ese protocolo no esta documentado.
- La inferencia en modo Fast exige un prefill exacto hasta los dos puntos de apertura de la coordenada y sin espacios finales; un prefill distinto puede romper la tokenizacion BPE de numeros negativos y degradar el control.
- Los benchmarks OOD (LIBERO-Plus 89,21%, LIBERO-Pro 79,15%) muestran una caida clara respecto a LIBERO-2000, por lo que la generalizacion fuera de distribucion no esta garantizada.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion; al ser un VLM, la generacion de texto libre puede contener errores no evaluados.
- La latencia reportada (92,0 ms P50) corresponde a una RTX 5090D con dos camaras LIBERO; en otro hardware puede no alcanzarse el umbral de 10 Hz.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del backbone Qwen3.5-9B y de los datasets LIBERO empleados en el entrenamiento.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-RL-LIBERO-Fast
- Pagina del proyecto: https://manyuan97.github.io/spar/
- Repositorio GitHub: https://github.com/manyuan97/spar
- Informe tecnico (PDF): https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- Coleccion SPAR en Hugging Face: https://huggingface.co/collections/manyuan97/spar-6b1aea59cad86fb813852a13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
