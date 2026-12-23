# Dexverse-CSI/DexVerse_DexFormer_space_single_right_full

## Resumen

DexVerse_DexFormer_space_single_right_full es un artefacto de configuracion publicado por Dexverse-CSI dentro del proyecto DexVerse, orientado a manipulacion diestra (dexterous manipulation) con una sola mano derecha. Segun la model card, no contiene pesos entrenados: se trata de un espacio canonico de slots de dedos de DexFormer, es decir, un diseno fijo de correspondencia entre articulaciones y slots que sirve como base para tareas de "cross-embodiment" (transferencia entre morfologias de mano distintas).

El repositorio incluye dos ficheros de configuracion: `morph.json`, que define el layout de slots, y `hands.json`, que especifica el orden de articulaciones y sus limites. Estos datos permiten mapear las articulaciones de una mano robotica concreta a un espacio comun de representacion, lo que facilita entrenar o evaluar politicas de manipulacion que generalicen entre distintas manos.

Su relevancia radica en que estandariza la representacion de la mano derecha en el benchmark DexVerse para tareas de un solo brazo, un paso previo necesario para comparar modelos de manipulacion diestra entre plataformas. No es un modelo de lenguaje ni un modelo generativo desplegable: es un componente de infraestructura de datos para investigacion en robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de configuracion, no un modelo con pesos) |
| Parametros totales | no disponible (sin pesos entrenados) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros JSON: `morph.json`, `hands.json`) |

## Arquitectura y entrenamiento

El artefacto no contiene una arquitectura neuronal con pesos: es un espacio canonico de slots de dedos de DexFormer, definido como un layout fijo de articulaciones a slots. La model card indica explicitamente "no trained weights". El repositorio se limita a dos ficheros JSON: `morph.json`, que contiene el layout de slots, y `hands.json`, que recoge el orden de articulaciones y sus limites.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO u otras), porque el artefacto no es un modelo entrenado. La innovacion tecnica destacable es la definicion de un espacio comun de representacion que permite el cross-embodiment entre distintas morfologias de mano en el benchmark DexVerse.

## Capacidades

- Definicion de un espacio canonico de slots de dedos para la mano derecha en el benchmark DexVerse (tareas de un solo brazo).
- Mapeo de articulaciones a slots mediante `morph.json`.
- Especificacion del orden de articulaciones y limites mediante `hands.json`.
- Soporte de cross-embodiment: representacion comun para transferir entre morfologias de mano.
- No incluye pesos entrenados, por lo que no realiza inferencia ni generacion.
- No dispone de tool calling, capacidades de agente, multilingues ni modos de razonamiento.

## Casos de uso

- Estandarizacion de representaciones de mano en investigacion: usar `morph.json` y `hands.json` para mapear las articulaciones de una mano robotica concreta al espacio canonico de DexFormer antes de entrenar politicas de manipulacion.
- Evaluacion comparativa en el benchmark DexVerse: emplear el layout de slots para alinear resultados de tareas single-arm entre distintos modelos y plataformas.
- Transferencia entre morfologias (cross-embodiment): reutilizar el espacio comun para adaptar politicas entrenadas en una mano a otra con distinto numero u orden de articulaciones.
- Integracion en pipelines de simulacion: cargar los limites de articulaciones de `hands.json` para configurar entornos simulados de manipulacion diestra.
- Desarrollo de datasets: normalizar trayectorias de mano derecha a slots canonicos para construir conjuntos de datos comparables.
- Prototipado de controladores: usar el layout como referencia para definir espacios de accion en control de manos roboticas de un solo brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no contiene pesos ni realiza inferencia.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica (los ficheros JSON se consumen directamente desde codigo de investigacion o simulacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (espacios canonicos de representacion para manipulacion diestra).

## Limitaciones y advertencias

- El artefacto no contiene pesos entrenados; no puede usarse para inferencia ni generacion.
- Solo cubre la mano derecha y tareas de un solo brazo del benchmark DexVerse.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.
- La fecha de creacion indicada (2026-12-23) es futura respecto a la informacion habitual; conviene verificar la procedencia del repositorio.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
