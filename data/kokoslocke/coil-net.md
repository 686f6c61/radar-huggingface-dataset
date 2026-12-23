# Kokoslocke/coil-net

## Resumen

Coil model v006-dd002 es un modelo ONNX desarrollado por Kokoslocke para el benchmark CoilStellaration, un problema de optimizacion de bobinas magneticas en el ambito de la fusion nuclear (stellarators). No es un modelo de lenguaje: se trata de una red neuronal especializada que propone conjuntos de bobinas y, mediante un grafo computacional con bucles y ramificaciones condicionales, verifica y repara automaticamente los requisitos fisicos del benchmark con pasos de Gauss-Newton amortiguado.

El modelo fue generado por un bucle de investigacion automatizado y se distribuye en formato ONNX con un tamano de repositorio de 0,2 GB. Su relevancia radica en que aborda la resolucion de restricciones fisicas dentro del propio grafo ONNX, combinando inferencia neuronal con correccion iterativa de restricciones, lo que permite desplegarlo como un artefacto autocontenido sin dependencias de codigo externo para la fase de reparacion.

La informacion disponible es limitada: no se publican datos sobre arquitectura interna, numero de parametros, licencia ni idiomas, y el pipeline no esta especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal por bobina con atencion entre bobinas, embebida en un grafo ONNX con bucles y condicionales (Loop/If) para reparacion mediante Gauss-Newton amortiguado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`v006-dd002/model.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea una red compartida por bobina que procesa todas las bobinas y configuraciones con atencion entre ellas, proponiendo un conjunto de bobinas (coilset). A continuacion, el propio grafo ONNX comprueba los cuatro requisitos del benchmark sobre las rejillas oficiales y, cuando alguno no se cumple, repara las bobinas aplicando pasos de Gauss-Newton amortiguado sobre los puntos peor valorados dentro de un bucle ONNX con ramas condicionales, hasta que la comprobacion pasa o se alcanza un limite de pasos.

El entrenamiento se realizo sobre parte del split de entrenamiento de `proxima-fusion/coilstellaration`, con seleccion de modelo mediante porciones reservadas del mismo split. El autor declara que el modelo no fue expuesto al split de evaluacion durante entrenamiento, ajuste ni seleccion. Se aplico un filtro que elimino formas de entrenamiento de ConStellaration situadas a menos de 0,05 radios menores de una frontera del split de evaluacion; el filtro uso unicamente formas e identificadores de frontera, sin resultados ni bobinas del split de evaluacion. No se detallan el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO, que en este dominio no aplican de forma directa.

## Capacidades

- Propuesta de conjuntos de bobinas para el benchmark CoilStellaration mediante una red por bobina con atencion entre bobinas.
- Verificacion automatica de los cuatro requisitos del benchmark sobre las rejillas oficiales dentro del propio grafo ONNX.
- Reparacion iterativa de restricciones incumplidas mediante Gauss-Newton amortiguado con control de pasos (Loop/If).
- Ejecucion autocontenida en formato ONNX, sin dependencias de codigo externo para la fase de reparacion.
- Evaluacion en seis vistas del benchmark: variable/loose, fixed/loose, variable/medium, fixed/medium, variable/tight y fixed/tight.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Optimizacion de bobinas en disenos de stellarator: el modelo propone un coilset y el grafo repara las restricciones fisicas en la misma pasada de inferencia, lo que permite explorar configuraciones candidatas rapidamente antes de validaciones costosas con codigo de elementos finitos.
- Integracion en pipelines de diseno asistido por computador: al ser un artefacto ONNX autocontenido, puede cargarse en entornos de inferencia estandar (ONNX Runtime) dentro de flujos de optimizacion de geometria magnetica.
- Generacion de candidatos iniciales para metodos de optimizacion clasicos: los coilsets propuestos y reparados sirven como punto de partida para refinamientos con solvers de mayor fidelidad.
- Evaluacion comparativa en el benchmark CoilStellaration: el modelo reporta tasas de resolucion estricta entre el 98% y el 100% en las seis vistas, lo que lo hace util como referencia en experimentos de investigacion.
- Prototipado de bucles de investigacion automatizados: el propio modelo fue producido por un bucle automatico, por lo que puede emplearse como ejemplo de integracion de inferencia neuronal con verificacion de restricciones en un grafo ONNX.
- Despliegue en entornos con recursos limitados: el repositorio ocupa 0,2 GB y la inferencia local reportada es de decenas de milisegundos por vista, adecuada para experimentacion en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre filas reservadas del split de entrenamiento (no el split oficial de evaluacion):

| Vista | Resueltos estrictamente | Tiempo (ms, local, aproximado) |
|---|---|---|
| variable/loose | 100% | 9,1267 |
| fixed/loose | 100% | 8,6547 |
| variable/medium | 99% | 22,6214 |
| fixed/medium | 98% | 27,3704 |
| variable/tight | 98% | 36,5278 |
| fixed/tight | 99% | 32,7205 |

No se han publicado resultados sobre el split oficial de evaluacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de 0,2 GB, cualquier GPU con soporte ONNX Runtime es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier modelo actual; no se detallan requisitos minimos.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: entre 8,65 ms y 36,53 ms por vista en inferencia local aproximada, segun los datos del autor; no se especifica el hardware empleado.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (redes neuronales para el benchmark CoilStellaration) ni datos de parametros, contexto, rendimiento o licencia de alternativas.

## Limitaciones y advertencias

- No se especifica la licencia, por lo que no puede confirmarse si el uso comercial esta permitido.
- Los resultados de rendimiento proceden de filas reservadas del split de entrenamiento, no del split oficial de evaluacion; el rendimiento real en evaluacion oficial no esta verificado en la informacion disponible.
- El autor declara que el modelo no fue expuesto al split de evaluacion, pero el filtro aplicado sobre formas cercanas a fronteras del split de evaluacion introduce una dependencia indirecta que conviene tener en cuenta al interpretar los resultados.
- No se dispone de informacion sobre sesgos, alucinacion ni limitaciones de idioma, ya que el modelo no es de lenguaje.
- No se detallan la arquitectura interna, el numero de parametros ni el proceso de entrenamiento (datos, hiperparametros, numero de epocas), lo que limita la reproducibilidad.
- La reparacion mediante Gauss-Newton amortiguado tiene un limite de pasos; si se alcanza sin cumplir los requisitos, el resultado puede ser un coilset no valido, aunque el autor no detalla la tasa de fallo en ese caso.
- El modelo esta disenado especificamente para el benchmark CoilStellaration y no es transferible a otras tareas sin reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Kokoslocke/coil-net
- Dataset del benchmark: `proxima-fusion/coilstellaration` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
