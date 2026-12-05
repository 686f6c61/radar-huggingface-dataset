# iatecoding/Mena-LAM-preview

## Resumen

Mena-LAM-preview es un potencial interatómico entrenado con aprendizaje automático (machine-learned interatomic potential, MLIP) orientado a cristales y superficies. Lo desarrolla Francesco Viola dentro del proyecto independiente Mena-Lab, un esfuerzo personal de carácter estudiantil, y se distribuye como vista previa de la familia de modelos de materiales Mena-LAM. Su función no es generar texto, sino predecir energías y fuerzas atómicas para simulaciones de dinámica molecular y relajaciones estructurales con precisión próxima a la de métodos de primeros principios, pero a un coste computacional muy inferior.

El modelo es deliberadamente compacto: 6,38 millones de parámetros y un único fichero de pesos de 25,6 MB (`mena-lam-400k.pt`), lo que lo hace apto para ejecutarse en hardware modesto. Se entrenó sobre conjuntos de datos de referencia en ciencia de materiales (OMat24, sAlex, MPtrj, MatPES y OMol25) y se describe en el preprint de Mena-LAM depositado en ChemRxiv.

Es relevante ahora porque ha quedado superado como modelo por defecto de materiales por Mena-LAM-6, y se mantiene publicado principalmente para comparación y reproducibilidad. Su interés práctico reside en su tamaño reducido, su licencia permisiva (CC BY 4.0 para los pesos) y su integración con el ecosistema Mena-Lab, que permite relajar estructuras cristalinas desde línea de comandos o vía API de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para potencial interatomico (MLIP); detalles internos no disponibles |
| Parametros totales | 6,38 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo atomistico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Pesos: CC BY 4.0; codigo: Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) mas `config.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificarla como un potencial interatomico aprendido para cristales y superficies, empaquetado como red PyTorch. El nombre del preprint ("Minimal Edge Node Centric Architecture") sugiere un diseno centrado en nodos y aristas con un sesgo hacia la simplicidad y el bajo coste, coherente con los 6,38 millones de parametros y los 25,6 MB de pesos. No se especifican en la informacion disponible el numero de capas, el esquema de message passing ni los hiperparametros de entrenamiento.

El entrenamiento utilizo cinco conjuntos de datos de referencia en el dominio: OMat24, sAlex, MPtrj, MatPES y OMol25. La model card no indica el numero total de tokens ni de estructuras, la composicion exacta del dataset, ni si se aplicaron etapas de ajuste fino o aprendizaje por refuerzo. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion, que en cualquier caso no aplican a este tipo de modelo.

## Capacidades

- Prediccion de energias y fuerzas atomicas para estructuras cristalinas y superficies.
- Relajacion estructural de geometrias atomicas (comando `mena relax structure.cif --model lam-400k`).
- Simulaciones de dinamica molecular con un potencial subrogado de coste reducido.
- Integracion como calculadora de ASE mediante `from mena_app import calculator`.
- Ejecucion local con pesos descargables desde Hugging Face Hub.
- Uso como referencia de comparacion frente a Mena-LAM-6.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Relajacion de estructuras cristalinas: el modelo permite optimizar geometrias de celdas unitarias a partir de ficheros CIF mediante el comando `mena relax`, sustituyendo calculos DFT costosos por una evaluacion neuronal rapida.
- Cribado de materiales a gran escala: con solo 25,6 MB de pesos, se puede desplegar en muchos nodos en paralelo para prefiltrar candidatos antes de validarlos con metodos de primeros principios.
- Dinamica molecular de superficies: la orientacion explicita a superficies lo hace util para estudiar relajaciones y reconstrucciones superficiales en catalisis o crecimiento de peliculas.
- Reproduccion de resultados comparativos: al conservarse como vista previa frente a Mena-LAM-6, sirve para replicar comparaciones y verificar la evolucion de la familia de modelos.
- Prototipado en entornos con recursos limitados: su tamano permite ejecutarlo en estaciones de trabajo sin GPU dedicada de gama alta, lo que facilita pruebas rapidas de pipelines de simulacion.
- Docencia e investigacion exploratoria: el proyecto Mena-Lab es de codigo abierto (Apache-2.0) y esta pensado para que estudiantes e investigadores puedan inspeccionar, modificar y reentrenar el modelo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Matbench Discovery (recalculado con `#418`) | CPS 0,873; F1 0,911; kappa SRME 0,307; RMSD AUC 0,787 |
| Matbench Discovery (protocolo previo a `#418`) | CPS 0,849 |

La model card precisa que Mena-LAM-preview no es una entrada publica en el leaderboard: sus predicciones almacenadas se recalcularon localmente bajo el protocolo actualizado `#418` de Matbench Discovery, que incluye resincronizacion del hull MP2020 y RMSD AUC. No se proporcionan comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano de pesos (25,6 MB) el modelo cabe holgadamente en cualquier GPU moderna, incluso en modelos de gama de entrada.
- GPU recomendadas: cualquier GPU con soporte CUDA; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual e incluso en CPU para estructuras pequenas.
- Opciones de despliegue: paquete Mena-Lab (`pip install` desde el repositorio de GitHub), interfaz web `mena webapp`, CLI `mena relax` y API `mena_app.calculator`; tambien descarga directa de pesos con `huggingface_hub`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Estado |
|---|---|---|---|---|
| Mena-LAM-preview | 6,38 M | Potencial interatomico (cristales y superficies) | CC BY 4.0 (pesos), Apache-2.0 (codigo) | Vista previa, superado por Mena-LAM-6 |
| Mena-LAM-6 | no disponible | Potencial interatomico | no disponible | Modelo por defecto de materiales en Mena-Lab |
| Otros MLIP (p. ej. MACE, CHGNet) | no disponible | Potencial interatomico | no disponible | no disponible en la informacion |

La informacion proporcionada solo permite comparar con Mena-LAM-6, del que no se detallan parametros ni licencia. No se dispone de datos de otros potenciales interatomicos para una comparativa numerica rigurosa.

## Limitaciones y advertencias

- Modelo superado: la propia model card indica que Mena-LAM-6 lo reemplaza como modelo por defecto de materiales; su uso en produccion deberia justificarse por comparacion o reproducibilidad.
- Ambito restringido: disenado para cristales y superficies; su comportamiento en otros dominios (moleculas aisladas complejas, liquidos, sistemas fuera del dominio de entrenamiento) no esta documentado.
- Sin datos de sesgo ni de robustez fuera de distribucion mas alla del benchmark Matbench Discovery.
- Riesgo de extrapolacion: como todo MLIP, puede producir energias y fuerzas poco fiables en configuraciones atomicas alejadas de los datos de entrenamiento; conviene validar con DFT en casos criticos.
- No es una entrada publica del leaderboard de Matbench Discovery, por lo que sus metricas no son directamente equiparables a las de entradas oficiales.
- Licencia de pesos CC BY 4.0: permite uso comercial con atribucion; el codigo es Apache-2.0. Es necesario citar el preprint y el repositorio Mena-Lab.
- Proyecto personal e independiente, sin el respaldo de una institucion ni de un equipo grande; el mantenimiento y el soporte pueden ser limitados.
- No se documentan requisitos de version de PyTorch ni compatibilidad con otras librerias de atomistica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iatecoding/Mena-LAM-preview
- Repositorio Mena-Lab: https://github.com/iatecoding/mena-lab
- Preprint en ChemRxiv: https://chemrxiv.org/doi/full/10.26434/chemrxiv.15013103/v1
- Modelo sucesor Mena-LAM-6: https://huggingface.co/iatecoding/Mena-LAM-6
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
