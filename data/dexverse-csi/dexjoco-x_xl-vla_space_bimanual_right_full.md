# Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_right_full

## Resumen

DexJoCo-X_XL-VLA_space_bimanual_right_full es un espacio latente (space) de mano derecha asociado a politicas VLA (Vision-Language-Action) para manipulacion diestra y bimanual en el benchmark DexJoCo-X. Lo publica la organizacion Dexverse-CSI en Hugging Face dentro de la categoria de robotica, con etiquetas de manipulacion diestra y cross-embodiment. El artefacto representa un espacio latente de mano XL-VLA de 32 dimensiones, entrenado sobre 21 celdas (cells) del benchmark.

La relevancia del recurso radica en que desacopla la representacion de la mano derecha de la politica bimanual completa, permitiendo reutilizar el mismo espacio latente entre politicas y brazos. La model card reporta un error de codificacion-decodificacion (encode-decode) de 0,35 grados de media y 0,77 grados en el peor caso sobre las celdas de entrenamiento, lo que da una medida cuantitativa de la fidelidad del espacio latente.

No se dispone de informacion sobre arquitectura, numero de parametros, contexto, idiomas ni licencia; el repositorio aparece con un tamano de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (espacio latente XL-VLA de 32 dimensiones para mano derecha) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio figura con 0,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un espacio latente de 32 dimensiones (XL-VLA hand latent) para la mano derecha, orientado a politicas bimanuales sobre el benchmark DexJoCo-X. El entrenamiento cubre 21 celdas del benchmark y no se reservaron celdas held-out (held-out cells: none), por lo que no hay una particion de evaluacion independiente declarada.

La model card reporta el error de codificacion-decodificacion del espacio latente: media de 0,35 grados y peor caso de 0,77 grados sobre las celdas de entrenamiento. Los ajustes de entrenamiento se encuentran en el archivo `settings.json` del repositorio. No se detallan en la informacion proporcionada el tipo de backbone, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Representacion latente de la mano derecha para politicas bimanuales de manipulacion diestra.
- Integracion con el espacio latente de la mano izquierda (DexJoCo-X_XL-VLA_space_bimanual_left_full) para formar politicas bimanuales completas.
- Soporte declarado de cross-embodiment, segun las etiquetas del repositorio.
- Codificacion y decodificacion de configuraciones de mano con un error medio de 0,35 grados y peor caso de 0,77 grados.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Politicas bimanuales de manipulacion diestra: emparejar este espacio con el de la mano izquierda para construir una politica VLA completa que coordine ambas manos en tareas del benchmark DexJoCo-X.
- Reutilizacion cross-embodiment: emplear el espacio latente de 32 dimensiones como interfaz comun entre distintas morfologias de mano derecha, reduciendo el coste de adaptar politicas a nuevas manos.
- Evaluacion de fidelidad de representaciones: usar el error de encode-decode (0,35 grados de media) como metrica de control al comparar espacios latentes alternativos para la misma mano.
- Investigacion en aprendizaje por imitacion: entrenar politicas sobre el espacio latente en lugar de sobre articulaciones crudas, lo que reduce la dimensionalidad de la accion a 32 dimensiones.
- Reproduccion de experimentos: cargar `settings.json` y las 21 celdas de entrenamiento para replicar los resultados del benchmark DexJoCo-X en tareas bimanuales.
- Desarrollo de controladores de mano derecha en simulacion: decodificar comandos latentes a configuraciones articulares de la mano derecha con un error acotado por debajo de 0,77 grados en el peor caso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error encode-decode, media (celdas de entrenamiento) | 0,35 grados |
| Error encode-decode, peor caso (celdas de entrenamiento) | 0,77 grados |
| Celdas de entrenamiento | 21 |
| Celdas held-out | ninguna |

No se han publicado resultados de benchmarks de tareas (tasa de exito, recompensa, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio figura con 0,0 GB y no se declara el tamano del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Mano | Dimension latente | Celdas de entrenamiento | Error encode-decode | Licencia |
|---|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_bimanual_right_full | derecha | 32-D | 21 | 0,35 deg media / 0,77 deg peor | no disponible |
| DexJoCo-X_XL-VLA_space_bimanual_left_full | izquierda | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El espacio esta disenado exclusivamente para la mano derecha; usarlo en la mano izquierda requiere el espacio correspondiente (DexJoCo-X_XL-VLA_space_bimanual_left_full).
- No se reservaron celdas held-out, por lo que no existe una evaluacion independiente declarada del espacio latente.
- El error de encode-decode reportado (0,35 grados de media, 0,77 grados en el peor caso) corresponde solo a las celdas de entrenamiento y no garantiza generalizacion a configuraciones no vistas.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El repositorio aparece con 0,0 GB y sin descargas ni likes, lo que impide verificar la disponibilidad efectiva de los pesos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje.
- No se especifican requisitos de hardware ni formatos de despliegue, lo que dificulta su integracion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_right_full
- Espacio de la mano izquierda: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_left_full
- Archivo de ajustes de entrenamiento: `settings.json` (referenciado en la model card, sin URL directa proporcionada)
