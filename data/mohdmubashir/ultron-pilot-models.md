# MOHDMUBASHIR/ULTRON-Pilot-Models

## Resumen

ULTRON-Pilot-Models es un repositorio de adaptadores LoRA (PEFT) y checkpoints de entrenamiento reanudables publicados por Mohammed Mubashir Uddin Faraz, desarrollados en el marco del proyecto academico ULTRON / VERL-X (curso WPI CS541, otono de 2026). Los adaptadores se aplican sobre el modelo base Qwen/Qwen3.8-27B y se entrenaron para estudiar si el entrenamiento puede ensenar a un modelo de razonamiento a terminar su propio razonamiento en el momento adecuado, en lugar de depender de un presupuesto de pensamiento externo.

El repositorio no contiene un modelo completo, sino artefactos de investigacion: adaptadores LoRA finales (r=16, alpha=32) y checkpoints completos de entrenamiento (pesos, estado del optimizador, scheduler y RNG) de distintos brazos experimentales (S, D1, D2-pilot, replay-D1 y H4 A/B). Los adaptadores D1, replay y H4 son ademas obras derivadas del profesor Qwen/Qwen3.8-Flash-Next-FP8, por lo que arrastran las condiciones de la licencia comunitaria Qwen 1.0.

Su relevancia es principalmente de reproducibilidad: se trata de evidencia de ingenieria liberada para archivo y repeticion de experimentos, sin ajuste de seguridad y sin resultados de evaluacion registrados. El tamano del repositorio es de 18,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; r=16, alpha=32, dropout 0 |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base es de 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado sobre el estudiante en 4 bits (nf4, doble cuantizacion, computo en bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | `other` (apache-2.0-with-qwen-community-1.0-notice); las partes derivadas del estudiante siguen Apache-2.0 y las derivadas del profesor, la licencia comunitaria Qwen 1.0 |
| Formato de pesos | safetensors (adaptadores LoRA) y `.pt` (checkpoints completos de PyTorch) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y alpha 32, sin dropout, aplicados sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj` del modelo base Qwen/Qwen3.8-27B en su revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. El entrenamiento se realizo sobre el estudiante cuantizado a 4 bits (nf4). El `adapter_config.json` conserva la ruta de cluster original en `base_model_name_or_path`, por lo que es necesario cargar el modelo base de forma explicita.

El diseno experimental compara varias senales de entrenamiento sobre soluciones verificadas a problemas de programacion publicos (split de entrenamiento de CodeContests y fuentes publicas relacionadas). El brazo S usa autoentrenamiento verificado con entropia cruzada sobre las soluciones correctas del propio estudiante. El brazo D1 combina 0,75 de entropia cruzada con 0,25 de divergencia KL forward por buckets frente a la distribucion del profesor Qwen/Qwen3.8-Flash-Next-FP8 (top-64 mas la etiqueta think y cola). El brazo D2-pilot es D1 con el termino de entropia cruzada del objetivo think multiplicado por 4/3. Los brazos H4 A y B corresponden a otra variante experimental. No se utilizo ningun elemento de evaluacion reservado durante el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen/Qwen3.8-27B, con adaptadores orientados a aprender cuando finalizar el razonamiento (etiqueta think).
- Destilacion de distribuciones de un profesor (Qwen/Qwen3.8-Flash-Next-FP8) en los brazos D1, D2-pilot, replay y H4, mediante KL forward por buckets.
- Autoentrenamiento verificado con soluciones correctas de problemas de programacion (brazo S).
- Entrenamiento sobre datos de programacion competitiva (CodeContests), orientado a tareas de codigo y resolucion de problemas.
- Capacidades de vision potenciales heredadas del modelo base: la carga de ejemplo usa `AutoModelForImageTextToText`, lo que sugiere un base multimodal, aunque la model card no detalla capacidades de vision.
- No se documentan capacidades de tool calling, agentes, audio ni multilingues especificas para estos adaptadores.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar los adaptadores y checkpoints con la revision exacta del modelo base para repetir los brazos S, D1 y D2-pilot y verificar los resultados del proyecto ULTRON.
- Estudio de control del razonamiento: analizar si los adaptadores aprenden a emitir la etiqueta think en el momento adecuado sin presupuesto externo de pensamiento, comparando curvas de entrenamiento entre brazos.
- Investigacion sobre destilacion por KL: reutilizar los adaptadores D1 como punto de partida para experimentos de destilacion de distribuciones top-64 con profesor Qwen/Qwen3.8-Flash-Next-FP8.
- Evaluacion academica de tecnicas de autoentrenamiento verificado: emplear el brazo S para estudiar el efecto de entrenar con soluciones propias verificadas en tareas de programacion competitiva.
- Auditoria de reproducibilidad: usar `MANIFEST.tsv` y los ficheros `.sha256` para verificar la integridad de cada artefacto frente a su ruta original de cluster.
- Formacion y docencia: servir como ejemplo practico de entrenamiento LoRA en 4 bits (nf4) con PEFT y BitsAndBytes sobre un modelo de 27B, incluida la gestion de checkpoints reanudables con estado de optimizador y RNG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no reclama ningun resultado de evaluacion: la evaluacion registrada (K = 2) no se completo y no existe resultado K = 2. Se menciona una comparacion exploratoria pequena en el repositorio de codigo, sin cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo de carga usa el modelo base de 27B en 4 bits (nf4 con doble cuantizacion), lo que reduce sustancialmente el requisito frente a bfloat16, pero no se indica una cifra concreta.
- GPU recomendadas: no disponible. Por el tamano del modelo base (27B en 4 bits) y el uso de `device_map="auto"`, se requiere al menos una GPU con suficiente memoria para el modelo cuantizado; no se especifican modelos concretos.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers` (AutoModelForImageTextToText), `BitsAndBytesConfig` y `peft` (PeftModel). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 18,7 GB e incluye checkpoints completos `.pt` ademas de los adaptadores.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion. Como referencia contextual, el modelo base es Qwen/Qwen3.8-27B (Apache-2.0) y el profesor de destilacion es Qwen/Qwen3.8-Flash-Next-FP8 (licencia comunitaria Qwen 1.0), pero no se ofrecen datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- Artefactos de investigacion: liberados para reproducibilidad y archivo, no para uso en produccion.
- Sin ajuste de seguridad: los adaptadores son exploratorios y no han recibido entrenamiento de seguridad.
- Sin resultados de evaluacion: la evaluacion registrada (K = 2) no se completo; no existe resultado K = 2 y la model card no reclama ningun resultado.
- Una sola ejecucion por configuracion: los resultados pueden variar segun la semilla.
- Restricciones de licencia: los brazos con profesor (D1, D2-pilot, replay y H4) son obras derivadas de Qwen/Qwen3.8-Flash-Next-FP8, por lo que se aplican el aviso y las condiciones de la licencia comunitaria Qwen 1.0, incluidos requisitos para uso comercial a gran escala. Solo los brazos S sin profesor son puramente Apache-2.0.
- Carga no trivial: `adapter_config.json` conserva la ruta de cluster original en `base_model_name_or_path`; es obligatorio pasar el modelo base y la revision explicitamente.
- Riesgo de seguridad en checkpoints: los ficheros `.pt` son pickles de PyTorch; deben cargarse solo con `torch.load(path, weights_only=False)` y unicamente desde este repositorio.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto para los adaptadores.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion; al heredar el modelo base, los riesgos del base no estan caracterizados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-Pilot-Models
- Adaptadores intermedios: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Codigo del proyecto: https://github.com/machackgo/ULTRON-VERLX
- Proyecto completo del equipo: https://github.com/machackgo/CS541-ULTRON-Team-Research
