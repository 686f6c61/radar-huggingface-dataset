# Natehuby76/starpilot-nav-models

## Resumen

`Natehuby76/starpilot-nav-models` es un repositorio de artefactos compilados para el sistema de conduccion asistida StarPilot, no un modelo de lenguaje. Contiene tres ficheros binarios de modelos de conduccion (formato `_driving_tinygrad.pkl`) destinados a la ruta de inferencia con GPU externa (denominada "Chestnut") de StarPilot. Los modelos base provienen de `commaai/openpilot_driving_models` (modelos N16 y Springbok de comma.ai), publicados bajo licencia MIT.

El repositorio incluye una version de N16 compilada sin cambios (`n16`), una variante de N16 con la cabeza de acciones reentrenada hacia Springbok (`n16s`) y un candidato de Springbok con los lectores de mapa y maniobra de N16 anadidos (`springbock_nav`). Todos los ficheros se verifican por tamano y SHA-256 contra una fila de catalogo antes de su uso.

Es relevante para desarrolladores que trabajan en el ecosistema openpilot/StarPilot y necesitan artefactos reproducibles con trazabilidad de hashes, aunque el autor lo marca explicitamente como experimental y no validado para carretera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de conduccion compilado a tinygrad; no es un transformer de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pkl` compilado con tinygrad (`<id>_driving_tinygrad.pkl`) |

Tamano del repositorio: 2.5 GB. Ficheros incluidos:

| ID | Descripcion | Tamano (bytes) | SHA-256 |
|---|---|---|---|
| `n16` | Modelo N16 de comma compilado sin cambios | 827796799 | `5f0525d85d9ddaf73a96d1d737202a0333f9cea54b122cda55ebc40af59a9007` |
| `n16s` | N16 con cabeza de acciones reentrenada hacia Springbok | 827796799 | `3ebc72838df313de42137d30ac967d0d137527a5e9bbdfa4f33e1eba97fb9381` |
| `springbock_nav` | Springbok con lectores de mapa y maniobra de N16 (candidato 2) | 801840347 | `17e7b77c6450cb9f0d060b5d3fe9e74f1f8570edc12263c72e3737c6e2b35ffd` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de los modelos base N16 y Springbok en la informacion proporcionada. Se sabe que son modelos de conduccion de comma.ai publicados en `commaai/openpilot_driving_models` (N16 en la carpeta `96244b1f-6c4e-4adc-848d-eccd0b44b182/12800` y Springbok en `96459b27-133d-440c-9c50-3eb0f95bcb58/32768`).

Los artefactos de este repositorio se generan compilando los modelos originales con `scripts/model_compiler.py --version v16 --gpu` (revision del compilador `9d0446a4ba8a532c8b674fb6ad795af015cd9dcf`) hacia el backend tinygrad. La variante `n16s` reentrena la cabeza de acciones de N16 hacia Springbok; `springbock_nav` anade a Springbok los lectores de mapa y maniobra de N16. Los recibos de compilacion con hashes de origen y revision del compilador se encuentran en `receipts/`.

## Capacidades

- Inferencia de conduccion en la ruta de GPU externa (Chestnut) de StarPilot.
- Prediccion de acciones de conduccion (cabeza de acciones).
- Lectura de mapa y maniobra en la variante `springbock_nav`.
- Verificacion de integridad por tamano y SHA-256 antes del uso.
- No dispone de capacidades de generacion de texto, codigo, vision general, tool calling ni razonamiento multilingue: no es un modelo de lenguaje.

## Casos de uso

- Validacion de compilacion en pipelines de desarrollo: usar los hashes SHA-256 para comprobar que un artefacto compilado coincide con la salida esperada del compilador en una revision concreta.
- Experimentacion con la ruta de GPU externa (Chestnut): desplegar `n16` como linea base sin cambios y comparar comportamiento frente a `n16s` y `springbock_nav`.
- Evaluacion de reentrenamiento de cabezas: emplear `n16s` para estudiar el efecto de reentrenar la cabeza de acciones de N16 hacia Springbok en entornos de simulacion.
- Investigacion de fusion de capacidades: usar `springbock_nav` para analizar como se comporta Springbok al incorporar los lectores de mapa y maniobra de N16.
- Reproducibilidad en investigacion: los recibos en `receipts/` permiten reconstruir el proceso de compilacion con hashes de origen y revision del compilador.
- Integracion en pruebas de regresion de StarPilot: verificar que los ficheros del bucket `models/v26/<id>/` cumplen el layout esperado antes de cargarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el autor indica que los artefactos son para la ruta de GPU externa (Chestnut) de StarPilot.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa por StarPilot en el layout `models/v26/<id>/<id>_driving_tinygrad.pkl`; backend tinygrad. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Natehuby76/starpilot-nav-models` (`n16`, `n16s`, `springbock_nav`) | Modelos de conduccion compilados (tinygrad) | 801-828 MB por fichero | MIT | Hugging Face (repo del autor) |
| `commaai/openpilot_driving_models` (N16) | Modelo de conduccion base | no disponible | MIT | Hugging Face |
| `commaai/openpilot_driving_models` (Springbok) | Modelo de conduccion base | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que los modelos son experimentales y no estan validados para carretera ("Not road-validated. Use at your own risk").
- No es un modelo de lenguaje: no debe evaluarse ni usarse como tal.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no aplican al tipo de modelo.
- La licencia MIT permite uso comercial, pero la ausencia de validacion en carretera implica un riesgo de seguridad importante en cualquier despliegue real.
- Los modelos derivados (`n16s`, `springbock_nav`) modifican cabezas o anaden modulos respecto a los originales de comma.ai; su comportamiento no esta documentado mas alla de la descripcion del repositorio.
- Dependencia de una revision concreta del compilador (`9d0446a4ba8a532c8b674fb6ad795af015cd9dcf`) y del formato tinygrad; cambios de version pueden invalidar los artefactos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validacion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Natehuby76/starpilot-nav-models
- Modelos base de comma.ai: https://huggingface.co/commaai/openpilot_driving_models
