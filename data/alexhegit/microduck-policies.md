# alexhegit/microduck-policies

## Resumen

MicroDuck policies (UniLab) es un archivo comunitario de politicas de control para el robot MicroDuck, almacenadas en formato ONNX y entrenadas con el stack UniLab (historicamente sobre ROCm). No es un modelo de lenguaje ni una red neuronal generativa de texto: se trata de un conjunto de politicas de aprendizaje por refuerzo (reinforcement learning) que mapean observaciones del robot a comandos de actuadores para ejecutar habilidades y pruebas de la Arena de MicroDuck. El repositorio lo mantiene el usuario `alexhegit` y se presenta explicitamente como una copia canonica agregada, distinta del paquete oficial `pollen-robotics/microduck-policies`.

El repositorio agrupa 22 politicas identificadas con la convencion `{stem}-{servo}-{trainer}-v{N}`, donde `stem` indica la habilidad o prueba (`sprint-dense2`, `pirouette180`, `sitstand`, etc.), `servo` el conjunto de parametros de motor (`xl330` para el estandar de Pollen, `hd1910` para la variante FT), `trainer` el stack de entrenamiento (`unilab`) y `vN` la revision. Cada politica se publica como un archivo `policies/{id}/{id}.onnx` acompanado de su propio README, con un indice legible por maquina en `manifest.json`, un mapa de redirecciones heredadas y notas de contrato de interfaz.

Su relevancia es practica para la comunidad de robotica: centraliza en un unico repositorio politicas dispersas en repositorios heredados, permite descargar cada archivo ONNX por URL directa y facilita que la Arena de MicroDuck cargue directamente cualquiera de estas politicas para competicion o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo exportada a ONNX (red neuronal de control; arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (los artefactos se distribuyen en ONNX sin cuantizacion declarada) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policies/{id}/{id}.onnx`), mas `manifest.json`, `LEGACY_REDIRECTS.md` y `CONTRACT.md` |

## Arquitectura y entrenamiento

Las politicas son modelos de control entrenados mediante aprendizaje por refuerzo con el stack UniLab, historicamente sobre GPU AMD con ROCm. El repositorio no documenta la topologia interna de las redes (capas, dimensiones de observacion o de accion) ni el numero de parametros; el contrato de interfaz se describe aparte en `CONTRACT.md`. Los artefactos se exportan a ONNX, lo que permite ejecutarlos en tiempo de inferencia sin depender del framework de entrenamiento.

El catalogo se organiza en tres categorias: `arena` (pruebas competitivas como `sprint-2m`, `hill-climb-1m5`, `sock-heist-6m`, `roller-sprint-2m` y `tug-of-war`), `skill` (habilidades como `sitstand`, `roulade` o `sprint with head upright`) y `dance` (piruetas de 180 y 360 grados). Hay dos conjuntos de parametros de motor: `xl330` (Pollen de serie, mayoritario) y `hd1910` (variante FT, usado en las piruetas y en las politicas de marcha `walk-sim-v1` y `walk-wet-yaw-trim`). La nomenclatura ha evolucionado: los antiguos sufijos `-rocm` se sustituyeron por `-xl330-unilab-`, y en `sprint-race-straight`, `hill-race` y `tug` la revision `v1` es la mas reciente porque la primera importacion numero las variantes segun el repositorio de origen y no segun la fecha; a partir de `v3`, un numero mayor implica version mas nueva.

## Capacidades

- Control de locomocion y habilidades del robot MicroDuck mediante inferencia ONNX a partir de observaciones del entorno.
- Politicas de sprint, escalada (`hill-climb`), roller sprint y competicion de la Arena (`tug-of-war`, `sock-heist`, `got-a-talent`).
- Habilidades discretas: sentarse y levantarse mediante la bandera `twist[0]`, roulade y sprint con sesgo de cabeza erguida.
- Danza: pirueta a ~180 grados sobre un pie y aproximacion a 360 grados con parametros HD1910.
- Marcha con parametros HD1910, incluida una variante calibrada frente a deriva de guinada en suelo mojado (`walk-wet-yaw-trim`, calibracion `left015`).
- Integracion directa con la Arena de MicroDuck indicando `alexhegit/microduck-policies:policies/{id}/{id}.onnx`.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidad multilingue: no es un modelo de lenguaje.

## Casos de uso

- Competicion en la Arena de MicroDuck: cargar directamente `alexhegit/microduck-policies:policies/sprint-dense2-xl330-unilab-v1/sprint-dense2-xl330-unilab-v1.onnx` en la URL de la Arena para participar en la prueba `sprint-2m`, sin necesidad de buscar el repositorio heredado correspondiente.
- Seleccion de politicas para un robot con motores XL330 de serie: el catalogo `xl330` cubre las pruebas de arena y habilidades basicas, por lo que se puede elegir la politica por categoria y prueba concreta.
- Validacion con motores HD1910: las politicas `pirouette180`, `pirouette360`, `walk-sim-v1` y `walk-wet-yaw-trim` estan especificamente entrenadas y calibradas para ese conjunto de parametros, lo que evita la perdida de rendimiento de reutilizar politicas XL330 con otros motores.
- Reproduccion de resultados historicos: el mapa `LEGACY_REDIRECTS.md` mantiene las correspondencias con los antiguos repositorios `*-rocm` y sus commits, de modo que las entradas existentes del leaderboard siguen resolviendose.
- Automatizacion de descargas y despliegue: `manifest.json` permite indexar por maquina todos los IDs, servos y categorias para construir un script de descarga desde `https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/{id}/{id}.onnx`.
- Integracion en pipelines de inferencia embebida: al estar exportadas a ONNX, las politicas pueden cargarse en runtimes ONNX de C++, Python o entornos embebidos sin el framework UniLab entrenador.
- Investigacion comparativa de recompensas: el catalogo incluye variantes del mismo esqueleto (`sprint-dense2`, `sprint-head-upright`, `sprint-stand`, `sprint-race-straight`) que facilitan comparar el efecto de la funcion de recompensa o del condicionamiento de comandos sobre una misma habilidad.
- Evaluacion de deriva y calibracion de guinada: la variante `walk-wet-yaw-trim` sirve como referencia calibrada para experimentos de marcha en condiciones adversas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta metricas numericas de rendimiento (tasas de exito en la Arena, tiempos de carrera, consumo, precision de guinada) ni comparativas cuantitativas frente a otras politicas. La unica referencia de caracter cualitativo es que la variante `pirouette360` logra en simulacion aproximadamente 300 grados y que su articulacion presenta riesgo de seguridad.

## Requisitos de hardware

- El repositorio ocupa 0.0 GB segun la informacion de Hugging Face, por lo que las politicas individuales son muy pequenas; no se especifican dimensiones de los tensores ONNX.
- Al ser modelos de control ONNX de Robotis, la inferencia prevista es sobre el hardware del propio robot o sobre una maquina de control de baja capacidad; no se dispone de cifras de VRAM concretas.
- No se indica GPU recomendada (A100, H100, RTX 4090 ni equivalentes) para inferencia, ni si las politicas caben o no en GPU de consumo; el entrenamiento se realizo historicamente sobre ROCm, pero el repositorio no aporta requisitos de entrenamiento.
- Opciones de despliegue: runtime ONNX en el robot o en un PC de control, y carga directa en la Arena de MicroDuck mediante la ruta `alexhegit/microduck-policies:policies/{id}/{id}.onnx`.
- No se documenta latencia, throughput ni frecuencia de control.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexhegit/microduck-policies | Politicas RL ONNX para MicroDuck (22 archivos) | no disponible | no aplica | Apache-2.0 | Hugging Face bajo `alexhegit` |
| pollen-robotics/microduck-policies | Paquete oficial de politicas MicroDuck | no disponible | no aplica | no disponible | Hugging Face bajo Pollen Robotics |
| Reposistorios heredados `*-rocm` | Politicas individuales previas a la agregacion | no disponible | no aplica | no disponible | Hugging Face (redirigidos a este repo) |

La diferencia principal frente al paquete de fabrica es que este repositorio es un archivo comunitario agregado, no la distribucion oficial, y presenta una convencion de nombres explicita y un indice legible por maquina (`manifest.json`) que el paquete de fabrica no documenta en la informacion disponible. No hay datos de rendimiento para comparar politicas entre si ni contra implementaciones alternativas de control.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo general: no dispone de texto, codigo, vision, tool calling, agentes ni idiomas; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- El repositorio es un archivo comunitario, no la fuente oficial de Polen Robotics; para uso en produccion conviene verificar el paquete de fabrica `pollen-robotics/microduck-policies`.
- Las politicas son especificas por servo: las `xl330` y las `hd1910` no son intercambiables sin recalibracion. `pirouette360-hd1910-unilab-v1` alcanza solo ~300 grados en simulacion y tiene riesgo de seguridad articular.
- La numeracion de revisiones es potencialmente confusa: en `sprint-race-straight`, `hill-race` y `tug`, `v1` es mas nueva que `v2` porque la primera importacion numero por repositorio de origen; solo desde `v3` un numero mayor implica version mas reciente. Los IDs nunca cambian los pesos.
- `tug-xl330-unilab-v2` comparte los mismos bytes que `hill-race-xl330-unilab-v2`, lo que indica posible duplicacion erronea en el catalogo.
- No se documenta el espacio de observacion, el espacio de accion ni las condiciones de seguridad; el archivo `CONTRACT.md` debe consultarse antes de desplegar.
- No hay metricas publicadas de rendimiento ni validacion independiente de las politicas en el repositorio (0 descargas y 0 likes en el momento de la consulta).
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de control de robotica fisico deben anadirse salvaguardas de seguridad en tiempo de ejecucion; el modelo no las proporciona.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexhegit/microduck-policies
- Paquete oficial de referencia: https://huggingface.co/pollen-robotics/microduck-policies
- Indice legible por maquina: https://huggingface.co/alexhegit/microduck-policies/blob/main/manifest.json
- Mapa de redirecciones heredadas: https://huggingface.co/alexhegit/microduck-policies/blob/main/LEGACY_REDIRECTS.md
- Contrato de interfaz: https://huggingface.co/alexhegit/microduck-policies/blob/main/CONTRACT.md
- Descarga directa de una politica: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/{id}/{id}.onnx
- Papers y blogs adicionales: no disponibles en la informacion proporcionada.
