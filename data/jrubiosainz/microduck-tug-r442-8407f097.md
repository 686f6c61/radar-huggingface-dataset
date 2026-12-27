# jrubiosainz/microduck-tug-r442-8407f097

## Resumen

`jrubiosainz/microduck-tug-r442-8407f097` es una política neuronal entrenada para la tarea "Tug of War" (tirar de la cuerda) dentro de la Microduck Arena, una competición de simulación con robots cuadrúpedos pequeños en MuJoCo. Lo publica el usuario de Hugging Face `jrubiosainz` como un "search remix": cada episodio de evaluación parte de la mejor puntuación publicada para esa semilla y aplica una búsqueda local que modifica únicamente unos pocos valores de acción cerca del final del episodio. No es un modelo de lenguaje ni un controlador para un robot físico: la propia model card indica explícitamente "Simulation only" y "Not a controller for a real robot".

El modelo deriva de una cadena de fusiones (merge) y ajustes finos de hasta 20 repositorios distintos de la comunidad Microduck (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio autor). Reutiliza la red de `microduck-tug-cup8-a66-g66-centre` para todos los episodios de copa y solo sustituye los cinco episodios de rating por variantes optimizadas. La relevancia es acotada: sirve como referencia de cómo se optimizan políticas mediante búsqueda dirigida en una arena reproducible con runners Linux x86_64 (numpy, MuJoCo y ONNX Runtime), no como modelo de propósito general.

La puntuación media obtenida en los cinco episodios de rating es de 169,046775 cm, con mejoras de entre 0,000721 cm y 0,090277 cm respecto al punto de partida. El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) embebida vía ONNX; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (control por pasos de simulación) |
| Tipos de cuantizacion | ONNX (formato exportado); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no aplica (política de control robótico) |
| Licencia | no disponible (los orígenes declaran ausencia de licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| SHA-256 de la política | `8407f0973594c36f25f4569d6888d67cd7c3dba556e95bdb91aca5cbf8d06698` |
| Modelos base | 20 repositorios (merge), véase sección de enlaces |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red más allá de identificarla como política exportada a ONNX para la ocean de Microduck (`microduck-policy`). El entrenamiento real proviene de una cadena de fusiones y fine-tuning colaborativo: `microduck-tug-cup8-a66-g66-centre` (del propio `jrubiosainz`), que hereda de `tug-cup7-tug14-search-own` (rumezhak), construido sobre `songkran-duck-tug14` (DenRakEiw). Sobre esa base se combinan policies de alinalabaz (rating v66, v69, v22, v21, v20, v19, v7) y de DenRakEiw (git-pull-force v17zs, v17zm, v17zt, v17, v16, rating v2).

La técnica destacada es la búsqueda local sobre episodios: cada "rating bout" parte del mejor resultado publicado para la semilla correspondiente y la búsqueda del autor ajusta acciones concretas cerca del final del episodio. Las primeras 26 acciones de cada episodio no se tocan. El resultado se revalida con el código propio del Arena y solo se conserva si mejora la puntuación. Se documenta evidencia de reproducibilidad mediante dos procesos Linux x86_64 independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y la misma traza, guardada en `x86-replay-receipt.json`.

## Capacidades

- Control de política para la tarea Tug of War en la Microduck Arena (episodios de rating por semilla 1 a 5 y episodios de copa).
- Ejecución determinista y verificable (mismo trace en dos procesos x86_64 independientes).
- Integración con MuJoCo 3.10.0, ONNX Runtime 1.24.4 y numpy 2.4.1 en el runner del Arena.
- Compatibilidad con el ecosistema de tags `microduck`, `microduck-policy` y `microduck-arena`.
- No proporciona generación de texto, visión, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa dentro de la Microduck Arena: usar la política para obtener la puntuación de referencia de cada semilla de rating y comparar contra futuros envíos.
- Reproducción de resultados en investigación: gracias a la traza y al SHA-256 documentado, se puede replicar el resultado en un runner x86_64 con las versiones fijadas de numpy, MuJoCo y ONNX Runtime.
- Estudio de optimización local de políticas: servir como ejemplo de búsqueda que modifica pocas acciones (25 valores en la semilla 5) y valida solo si mejora la métrica.
- Baseline para nuevos experimentos de RL o búsqueda en Tug of War: partir de 169,046775 cm de media para cuantificar ganancias.
- Análisis de reproducibilidad y trazabilidad: auditar la cadena de fusiones (20 modelos base) y verificar la licencia de cada origen.
- Catalogación y gestión de artefactos: usar la política ONNX como ejemplo de empaquetado compacto en Hugging Face con librería `microduck` y pipeline `robotics`.

## Benchmarks y rendimiento

| Episodio (semilla) | Puntuación (cm) | Punto de partida | Autor del episodio origen | Mejora de la búsqueda |
|---|---|---|---|---|
| Seed 1 | 169.07326 | 169.07144 | DenRakEiw (`git-pull-force-v17zs-169009`) | +0.001824 cm |
| Seed 2 | 169.21838 | 169.13251 | alinalabaz (`tug-rating-v66`) | +0.085872 cm |
| Seed 3 | 168.91412 | 168.82384 | alinalabaz (`tug-rating-v69`) | +0.090277 cm |
| Seed 4 | 169.47007 | 169.46935 | DenRakEiw (`git-pull-force-v17zm-169009`) | +0.000721 cm |
| Seed 5 | 168.55804 | 168.55804 | DenRakEiw (`git-pull-force-v17zt-169011`) | 0 cm (25 acciones ajustadas) |
| Media | 169.046775 | no disponible | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y se ejecuta sobre ONNX Runtime, compatible con CPU.
- GPU recomendadas: no especificadas; la evidencia de reproducibilidad se obtuvo en Linux x86_64 con numpy y ONNX Runtime, sin GPU mencionada.
- Cabe en GPU de consumo: sí, por tamaño del artefacto (0,0 GB), aunque no hay confirmación explícita en la model card.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 en el runner del Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r442-8407f097` | no disponible | no disponible | 169.046775 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | no disponible | no disponible (base de los episodios de copa) | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Comparativa limitada a datos de la model card: solo se dispone de la puntuación media del modelo evaluado y de los puntos de partida por semilla. No se han publicado parámetros ni contexto de las alternativas.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot físico.
- Riesgo de sobreajuste a la arena: la búsqueda solo modifica acciones cerca del final de episodios concretos; el rendimiento fuera de esas semillas puede diferir.
- Licencia no disponible: la mayoría de los modelos base no declara licencia, así que el uso comercial no está claramente autorizado. Solo `alexhegit/microduck-tug-rocm` es Apache-2.0 y su texto se incluye en `NOTICE`.
- Atribución y consentimiento: el autor reconoce que no pidió permiso a los autores de los modelos base y solicita que contacten por discusión si tienen objeciones.
- Ausencia de idiomas y contexto textual: no es un modelo de lenguaje, por lo que no aplican evaluaciones de sesgo, alucinación o cobertura lingüística.
- Reproducibilidad dependiente de versiones: los resultados documentados dependen de numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden alterar la traza.
- Tamaño de artefacto 0,0 GB y 0 descargas: la ficha refleja un estado inicial del repositorio, sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r442-8407f097
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (episodios de copa): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Cadena heredada (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Cadena heredada (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Contribuciones de alinalabaz (selección): https://huggingface.co/alinalabaz/microduck-tug-rating-v66 ; https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Contribuciones de DenRakEiw (selección): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009 ; https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente bajo Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Documento de evidencia (en el repo): `x86-replay-receipt.json`
- Lista de orígenes con revisiones y licencias (en el repo): `NOTICE`
