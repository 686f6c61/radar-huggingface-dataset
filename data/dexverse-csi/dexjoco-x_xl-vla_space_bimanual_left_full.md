# Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_left_full

## Resumen

DexJoCo-X_XL-VLA_space_bimanual_left_full es un espacio latente (latent space) para la mano izquierda de políticas bimanuales de manipulacion diestra, desarrollado por Dexverse-CSI dentro del benchmark DexJoCo-X. No es un modelo de lenguaje ni un VLA completo, sino una representacion latente de 32 dimensiones ("XL-VLA hand latent") que codifica el espacio de acciones de la mano izquierda y se usa junto con su contraparte derecha (DexJoCo-X_XL-VLA_space_bimanual_right_full) para construir políticas bimanuales.

El artefacto se entrenó sobre 21 celdas de entrenamiento del benchmark, sin celdas reservadas (held-out), y reporta un error de codificacion-decodificacion medio de 0,39 grados con un peor caso de 0,77 grados en las celdas de entrenamiento. Su relevancia radica en el enfoque cross-embodiment: un espacio latente compartido que permite transferir habilidades de manipulacion entre morfologias de mano distintas.

El repositorio aparece vacio (0,0 GB) en el momento de la consulta y no incluye pesos, configuracion ni licencia declarada, por lo que su uso en produccion no es viable con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (espacio latente VLA de 32 dimensiones para mano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,0 GB) |

## Arquitectura y entrenamiento

La model card describe un "XL-VLA hand latent" de 32 dimensiones asociado a la mano izquierda de políticas bimanuales. El entrenamiento se realizo sobre 21 celdas del benchmark DexJoCo-X para tareas bimanuales, sin celdas held-out, y el ajuste del espacio latente se evalua mediante error de codificacion-decodificacion en grados: 0,39 grados de media y 0,77 grados en el peor caso sobre las celdas de entrenamiento. Los ajustes de entrenamiento se almacenan en un archivo `settings.json` que no esta incluido en el repositorio.

No se dispone de informacion sobre el tipo de red (transformer, difusion, MLP), el numero de tokens o episodios de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, que en cualquier caso no son habituales en este tipo de artefactos de robotica.

## Capacidades

- Codificacion y decodificacion del espacio de acciones de la mano izquierda en un latente de 32 dimensiones.
- Integracion con la contraparte derecha para formar políticas bimanuales completas.
- Enfoque cross-embodiment: el espacio latente esta pensado para compartirse entre morfologias de mano.
- Evaluacion cuantitativa del error de reconstruccion angular (0,39 grados de media).
- No se documentan capacidades de generacion de texto, vision, tool calling, agentes ni multilingüismo.

## Casos de uso

- Entrenamiento de políticas bimanuales en simulacion: el latente izquierdo se combina con el derecho para definir el espacio de acciones de un agente que manipula objetos con dos manos en el benchmark DexJoCo-X.
- Transferencia cross-embodiment: al compartir un espacio latente de 32 dimensiones entre manos de distinta morfologia, se puede reutilizar una política entrenada en una mano para otra con un mapeo latente.
- Compresion de acciones para aprendizaje por refuerzo: representar las acciones de la mano izquierda en 32 dimensiones reduce la dimensionalidad del espacio de accion frente a control articular directo, lo que simplifica la exploracion.
- Evaluacion de calidad de representacion: el error de codificacion-decodificacion en grados sirve como metrica para comparar espacios latentes alternativos antes de entrenar políticas.
- Generacion de datos sinteticos de manipulacion: decodificar muestras del latente permite producir trayectorias de mano izquierda plausibles para aumentar datasets de demostracion.
- Investigacion en manipulacion diestra: como componente de referencia para reproducir experimentos del benchmark DexJoCo-X en tareas bimanuales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error de codificacion-decodificacion medio (celdas de entrenamiento) | 0,39 grados |
| Error de codificacion-decodificacion peor caso (celdas de entrenamiento) | 0,77 grados |
| Celdas de entrenamiento | 21 |
| Celdas held-out | ninguna |

No se han publicado resultados de benchmarks comparativos (exito de tarea, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos (0,0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; se trata de un espacio latente de robotica, no de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension latente | Licencia | Disponibilidad |
|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_bimanual_left_full | Latente de mano izquierda (bimanual) | 32 | no disponible | Repositorio vacio (0,0 GB) |
| DexJoCo-X_XL-VLA_space_bimanual_right_full | Latente de mano derecha (bimanual) | no disponible | no disponible | Contraparte citada en la model card |
| Otros espacios latentes VLA | no disponible | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable es la contraparte derecha del mismo proyecto, que debe usarse conjuntamente para políticas bimanuales. No se conocen otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene archivos (0,0 GB): no hay pesos, configuracion ni `settings.json`, por lo que el artefacto no se puede cargar ni ejecutar.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido.
- El espacio latente solo cubre la mano izquierda; usarlo de forma aislada en tareas bimanuales produce políticas incompletas.
- No hay celdas held-out, de modo que las metricas de error (0,39 grados de media, 0,77 grados en el peor caso) reflejan ajuste sobre entrenamiento y no capacidad de generalizacion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje.
- En produccion robotica, un error de hasta 0,77 grados en la reconstruccion angular puede acumularse en tareas de precision; se requiere validacion adicional en el simulador o en el robot real.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_left_full
- Contraparte derecha: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_right_full
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
