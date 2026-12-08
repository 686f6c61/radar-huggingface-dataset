# mahf708/e3smv3-lr-hist-samudrace

## Resumen

E3SMv3 LR historical coupled emulator (prerelease rc3) es un emulador acoplado atmosfera-oceano de una simulacion historica de baja resolucion de E3SMv3, desarrollado por el equipo de E3SM. Combina una atmosfera ACE de naturaleza estocastica con un oceano Samudra que incluye hielo marino, acoplados mediante `fme.coupled` siguiendo el esquema de SamudrACE. No es un lanzamiento de Ai2 ni esta respaldado por los desarrolladores de ACE o Samudra.

El modelo sustituye la ejecucion del modelo climatico fisico completo por un emulador neuronal de dos componentes que opera sobre una rejilla gaussiana de 1 grado (180 x 360). La atmosfera avanza en pasos de 6 horas (20 pasos por ciclo acoplado) y el oceano en pasos de 5 dias, de modo que un paso acoplado completo cubre 5 dias de simulacion. Los datos de entrenamiento provienen de los campos de la simulacion E3SMv3 `v3.LR.historical_0101`, con calendario noleap.

Es relevante ahora porque permite generar trayectorias climaticas decenales (hasta 10 anos de integracion libre) y hindcasts inicializados de 24 meses a una fraccion del coste computacional de E3SMv3, con condiciones de forzamiento disponibles para 1940-2064. Se distribuye como prerelease para pruebas, con checkpoints de 1,82 GB (atmosfera) y 345 MB (oceano), y requiere una version concreta de `fme` del repositorio E3SM-Project/ace.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Emulador climatico acoplado: atmosfera ACE (estocastica) + oceano Samudra con hielo marino (estocastico), acoplados via `fme.coupled` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal de integracion de hasta 10 anos en configuracion de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints en archivos tar (`checkpoints/atmosphere.tar`, `checkpoints/ocean.tar`); datos en NetCDF (`.nc`) |
| Libreria | `fme` (commit `190f4ab3f` de E3SM-Project/ace) |
| Rejilla | Gaussiana 1 grado (180 x 360), calendario noleap |
| Paso temporal | Atmosfera: 6 h (20 pasos por ciclo). Oceano: 5 dias. Paso acoplado: 5 dias |
| Tamano del repo | 231,7 GB |
| Descargas | 201 |
| Fecha de creacion | 2026-10-06 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El emulador es un sistema acoplado de dos redes neuronales estocasticas. La componente atmosferica (ACE) opera con un paso de 6 horas y se ejecuta 20 veces por cada paso del oceano; la componente oceanica (Samudra), que incluye hielo marino, avanza en pasos de 5 dias. El acoplamiento se gestiona mediante `fme.coupled`, el mismo mecanismo empleado en SamudrACE. Ambas componentes son estocasticas, lo que permite generar miembros de ensemble y repeticiones no identicas salvo cuando se fuerza `deterministic=true`.

El entrenamiento se realizo sobre los campos de la simulacion E3SMv3 `v3.LR.historical_0101`, remuestreados a una rejilla gaussiana de 1 grado (EAM desde ne30pg2 y MPAS desde IcoswISC30E3r5, interpolacion bilineal). No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). El forzamiento se suministra como ficheros anuales (1940-2064) por tipo; la subcarpeta `forcing_data/aerosol/` solo la usan los checkpoints de la revision `rc1`. La version rc3 incorpora una rampa de hielo marino respecto a rc2.

## Capacidades

- Emulacion de la atmosfera con paso de 6 horas y del oceano con paso de 5 dias, acoplados de forma consistente.
- Integracion libre de hasta 10 anos (730 pasos acoplados) desde condiciones iniciales suministradas (1985-01-01 y 2015-01-01).
- Hindcasts inicializados de 24 meses en modo ensemble desde un estado inicial proporcionado por el usuario.
- Generacion de miembros de ensemble y repeticiones (comportamiento estocastico por defecto; determinista si se configura).
- Conversion de ficheros de reinicio de E3SM a condiciones iniciales mediante `scripts/ic_recipe/`.
- Evaluacion contra salidas de E3SM: ejecucion acoplada iniciada desde una salida de E3SM y comparacion directa (`configs/evaluator.yaml`).
- Soporte de ejecucion en CPU (`FME_FORCE_CPU=1`), aunque lenta, y en GPU (Colab).
- Comprobaciones de integridad: smoke test con verificacion bit a bit y de mascara de NaN.
- No dispone de tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Generacion de trayectorias climaticas decenales: ejecutar 10 anos de integracion libre desde 1985-01-01 con `configs/inference.yaml` para estudiar la variabilidad interna del sistema acoplado sin el coste de E3SMv3.
- Hindcasts inicializados estacionales a interanuales: usar `configs/hindcast.yaml` para producir ensembles de 24 meses desde un estado inicial y evaluar la predictibilidad de la atmosfera y el oceano.
- Generacion de ensembles de incertidumbre: aprovechar la naturaleza estocastica de ambas componentes para crear multiples miembros y cuantificar la dispersion de las predicciones.
- Evaluacion de emuladores frente al modelo fisico: emplear `configs/evaluator.yaml` para arrancar desde salidas de E3SM y comparar directamente las trayectorias, midiendo el error de deriva del emulador.
- Estudios de sensibilidad al forzamiento: modificar los ficheros anuales de `forcing_data/` (1940-2064) para analizar la respuesta del sistema acoplado a distintos escenarios.
- Prototipado rapido en docencia o investigacion: el notebook de Colab y el smoke test (descarga de unos 2,6 GB) permiten validar el flujo de trabajo en una GPU de consumo o incluso en CPU antes de lanzar ejecuciones largas.
- Preparacion de condiciones iniciales personalizadas: convertir ficheros de reinicio de E3SM con `scripts/ic_recipe/` y validarlos con `scripts/check_ic.py` para iniciar experimentos desde fechas arbitrarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints suman aproximadamente 2,2 GB (1,82 GB atmosfera + 345 MB oceano), por lo que el modelo cabe holgadamente en GPUs de consumo, aunque el consumo real depende del tamano de lote y de la rejilla.
- GPU recomendadas: no se especifican; el quick start esta pensado para un entorno de ejecucion GPU de Colab.
- Cabe en GPU de consumo: si, segun el tamano de los checkpoints; no se detalla el modelo minimo.
- Opciones de despliegue: `fme` desde E3SM-Project/ace en el commit `190f4ab3f` (las versiones publicadas de ai2cm/ace no cargan estos checkpoints); ejecucion via `uv` o `pip`; modo CPU con `FME_FORCE_CPU=1`.
- Latencia y throughput: no disponibles. El smoke test ejecuta dos simulaciones de 10 dias con `deterministic=true`; la configuracion de inferencia cubre 730 pasos acoplados (10 anos).

## Comparativa con modelos similares

| Modelo | Tipo | Componentes | Paso acoplado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E3SMv3 LR historical coupled emulator (rc3) | Emulador climatico acoplado | ACE + Samudra | 5 dias | BSD-3-Clause | Hugging Face (prerelease) |
| SamudrACE | Emulador climatico acoplado | ACE + Samudra | no disponible | no disponible | no disponible |
| E3SMv3 (modelo fisico) | Modelo climatico completo | Atmosfera + oceano fisicos | no disponible | no disponible | E3SM-Project |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una prerelease para pruebas: los ficheros y el historial pueden cambiar; el autor pide contacto antes de publicar resultados que usen el modelo.
- No es un lanzamiento de Ai2 ni esta respaldado por los desarrolladores de ACE o Samudra.
- Requiere una version concreta de `fme` (commit `190f4ab3f` de E3SM-Project/ace); las versiones publicadas de ai2cm/ace no pueden cargar los checkpoints.
- Entrenado exclusivamente sobre una simulacion historica de baja resolucion de E3SMv3, por lo que hereda los sesgos del modelo fisico de origen y no debe interpretarse como observacion real.
- Riesgo de deriva en integraciones largas: la configuracion de evaluacion existe precisamente para medir la desviacion frente a E3SM.
- Ambas componentes son estocasticas; los resultados no son reproducibles bit a bit salvo con `deterministic=true`.
- La ejecucion en CPU es posible pero lenta.
- El repositorio ocupa 231,7 GB; las descargas parciales requieren seleccion explicita de ficheros.
- No es un modelo de lenguaje: no soporta tool calling, agentes, vision ni capacidades multilingues.
- Licencia BSD-3-Clause: permite uso comercial con atribucion, pero la condicion de prerelease y la falta de validacion publicada desaconsejan su uso en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahf708/e3smv3-lr-hist-samudrace
- Revision rc1: https://huggingface.co/mahf708/e3smv3-lr-hist-samudrace/tree/rc1
- Revision rc2: https://huggingface.co/mahf708/e3smv3-lr-hist-samudrace/tree/rc2
- Notebook de inicio rapido en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/mahf708/e3smv3-lr-hist-samudrace/blob/rc3/notebooks/colab_quickstart.ipynb
- Repositorio E3SM-Project/ace (commit requerido): https://github.com/E3SM-Project/ace/commit/190f4ab3f7d98a461cae54d3d71e4c6b8f5c8fd1
- Script de smoke test: https://huggingface.co/mahf708/e3smv3-lr-hist-samudrace/resolve/rc3/scripts/smoke_test.py
