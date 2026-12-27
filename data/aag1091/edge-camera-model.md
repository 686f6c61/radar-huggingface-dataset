# aag1091/edge-camera-model

## Resumen

`aag1091/edge-camera-model` es un artefacto de investigacion publicado por el usuario aag1091 en Hugging Face. No se trata de un modelo generativo completo, sino de un archivo `heads.npz` con cabezales de clasificacion ridge (regresion ridge de NumPy) entrenados sobre 96 ejemplos sinteticos del dataset `aag1091/edge-camera-data` en la condicion de redaccion variada. Los cabezales operan sobre caracteristicas de 576 dimensiones extraidas por un backbone congelado SmolLM2 135M que no se incluye en el repositorio.

El artefacto resuelve un problema muy acotado: dado un spans textual extraido de una gramatica sintetica estrecha, asignar puntuaciones a cuatro roles (target, protected, album, rating) y detectar conflictos mediante dos coeficientes adicionales (u, c) sobre el ultimo token del prompt. El backbone, el tokenizador y el runtime se distribuyen por separado, y el propio autor advierte que el archivo no puede generar texto ni operar un dispositivo por si solo.

Su relevancia es limitada y estrictamente academica: sirve como reproduccion historica de un experimento de investigacion sobre asignacion tipada de roles con un decoder externo, no como modelo desplegable. El repositorio ocupa 0.0 GB, no tiene descargas ni likes, y no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales de clasificacion lineal ridge (NumPy) sobre embeddings de SmolLM2 135M congelado |
| Parametros totales | No disponible (pesos almacenados en `heads.npz`; dimension de entrada 576, cuatro columnas de salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone SmolLM2 135M no incluido) |
| Tipos de cuantizacion | No disponible (pesos NumPy en `heads.npz`, sin cuantizacion publicada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | NumPy `.npz` (`heads.npz`, SHA-256 `07d7b7816c26a3c70fc2b2f196498801a48f6f42c121e3ce7712ea6fdc9a87fe`) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal profunda entrenada de extremo a extremo. Se compone de cabezales de clasificacion ridge implementados en NumPy, ajustados sobre 96 ejemplos sinteticos en la condicion de redaccion variada del dataset `aag1091/edge-camera-data`. Las puntuaciones de rol se calculan como el producto de un embedding normalizado de 576 dimensiones (tomado en el ultimo token de cada span candidato) por una matriz `w`, sumado a un sesgo `b`. Las columnas de salida, en orden, son target, protected, album y rating.

El ultimo token del prompt se usa con los coeficientes `u` y `c` para puntuar ausencia o presencia de conflicto. Existe ademas un control lexico con los parametros `a`, `d` y `vocab`. El autor indica que el decoder original impone asignaciones de rol tipadas y que una politica separada debe verificar todos los efectos propuestos. No se documentan tokenizacion, proceso de entrenamiento con RLHF/DPO ni innovaciones tecnicas adicionales. El estudio emplea una gramatica sintetica estrecha y se presenta como artefacto de investigacion para previsualizaciones simuladas.

## Capacidades

- Clasificacion de spans en cuatro roles (target, protected, album, rating) mediante cabezales ridge sobre embeddings congelados de SmolLM2 135M.
- Deteccion de conflictos por ausencia/presencia usando los coeficientes `u` y `c` sobre el ultimo token del prompt.
- Control lexico mediante los parametros `a`, `d` y `vocab`.
- Asignacion de roles tipada, siempre que el decoder original (distribuido aparte) imponga las restricciones.
- No genera texto.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multimodales (vision, audio) pese a la etiqueta "camera" del nombre.
- Capacidades multilingues no disponibles.

## Casos de uso

- Reproduccion academica del experimento: cargar `heads.npz` con `numpy.load(..., allow_pickle=False)` y verificar las puntuaciones de rol sobre los mismo ejemplos sinteticos del split de entrenamiento.
- Analisis de ablacion sobre condicion de redaccion: comparar las puntuaciones ridge entre distintas variantes linguisticas de la gramatica sintetica para estudiar sesgo de formulacion.
- Investigacion sobre asignacion tipada de roles: integrar los cabezales en un pipeline con el decoder original y una politica de verificacion para evaluar si el tipado reduce efectos no deseados.
- Validacion de control lexico: usar los parametros `a`, `d` y `vocab` como linea base frente a los cabezales ridge en tareas de deteccion de conflictos.
- Docencia sobre calibracion de clasificadores lineales: emplear los 96 ejemplos sinteticos y los cabezales ridge para ilustrar sobreajuste y varianza con muestras muy pequenas.
- Pruebas de infraestructura de inferencia: usar el archivo como entrada minima para validar servidores de caracteristicas que expongan embeddings de 576 dimensiones de SmolLM2 135M.
- Auditoria de reproducibilidad: comprobar el SHA-256 del archivo y regenerar las metricas del archivo de reproduccion historica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el archivo de cabezales; al ser matrices NumPy de entrada 576, la huella es minima (orden de kilobytes). El requisito real lo determina el backbone SmolLM2 135M, que debe ejecutarse por separado.
- GPU recomendadas: no disponible. SmolLM2 135M cabe en CPU y en cualquier GPU consumer con varios cientos de MB de VRAM.
- Cabe en GPU consumer: si, siempre que se ejecute el backbone; el archivo `heads.npz` por si solo no requiere GPU.
- Opciones de despliegue: carga directa con `numpy.load` (allow_pickle=False); el backbone SmolLM2 135M puede servirse con transformers, llama.cpp, Ollama, vLLM o TGI, aunque la informacion proporcionada no detalla integraciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aag1091/edge-camera-model | Cabezales ridge sobre 576-d (backbone SmolLM2 135M aparte) | No disponible | Sin benchmarks | No disponible | Hugging Face (0 descargas) |
| SmolLM2 135M | 135M | No disponible en la informacion proporcionada | No disponble en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Clasificadores ridge de referencia (scikit-learn) | Depende de embedding | No aplica | No disponible | BSD-3-Clause (scikit-learn) | Repositorio oficial |
| Alternativas de cabezales lineales sobre MiniLM | Cabezales de dimension variable | Depende de backbone | No disponible | Depende del backbone | Hugging Face |

La comparativa es orientativa: no se dispone de metricas publicadas para `edge-camera-model` ni de resultados de modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El archivo no genera texto ni opera dispositivos; el backbone, tokenizador y runtime son componentes separados no incluidos.
- Artefacto de investigacion con 96 ejemplos sinteticos y gramatica estrecha; el propio autor advierte que no se ha establecido generalizacion entre dispositivos ni despliegue autonomo.
- Riesgo elevado de sobreajuste y de alucinacion de puntuaciones por la muestra minima y la falta de validacion fuera de dominio.
- Sesgos conocidos: no disponibles; probable sesgo derivado de la gramatica sintetica y de la condicion de redaccion variada.
- Licencia no disponible: no puede asumirse uso comercial ni redistribucion sin consultar al autor.
- No hay pipeline, idiomas ni cuantizaciones declaradas; cualquier despliegue requiere reconstruir el stack completo.
- Las asignaciones de rol deben validarse con el decoder original y una politica separada que compruebe todos los efectos; no usar como unica fuente de decision.

## Enlaces

- Hugging Face: https://huggingface.co/aag1091/edge-camera-model
- Dataset de entrenamiento: https://huggingface.co/datasets/aag1091/edge-camera-data
- Framework de investigacion: https://github.com/aag1091-alt/edge-model-training
