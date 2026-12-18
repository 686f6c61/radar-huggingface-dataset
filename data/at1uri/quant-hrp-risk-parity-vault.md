# At1uri/quant-hrp-risk-parity-vault

## Resumen

`At1uri/quant-hrp-risk-parity-vault` no es un modelo de lenguaje ni una red neuronal: es un vault de investigacion en Python publicado en Hugging Face que implementa Hierarchical Risk Parity (HRP), el algoritmo de asignacion de carteras propuesto por Marcos Lopez de Prado. El repositorio contiene una libreria de asignacion de riesgo multi-activo con distancia de correlacion $d_{ij} = \sqrt{0.5(1 - \rho_{ij})}$, clustering jerarquico aglomerativo, cuasi-diagonalizacion de la matriz (seriation) y biseccion recursiva por varianza inversa.

El problema que resuelve es la inestabilidad numerica de la optimizacion de Markowitz clasica (Minimum-Variance), que requiere invertir la matriz de covarianzas y produce pesos extremos cuando la matriz esta mal condicionada. HRP evita la inversion matricial y construye una jerarquia de correlaciones, lo que reduce la concentracion de pesos y la exposicion a colas. El vault incluye un evaluador out-of-sample que compara HRP, Min-Var y `1/N` en volatilidad anualizada, ratio de Sharpe, CVaR diario al 95 % e indice HHI.

Es relevante ahora porque el codigo va acompanado de un manifiesto de integridad SHA-256, una suite de verificacion ejecutable y un ecosistema de artefactos asociados (studio interactivo, motor de asignacion y dataset de benchmarks), lo que facilita su evaluacion reproducible por parte de investigadores cuantitativos. No hay parametros, contexto ni arquitectura de red neuronal: es codigo de investigacion bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: libreria Python (no es un modelo neuronal) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | No aplica; codigo fuente Python y `MANIFEST.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El vault implementa el pipeline clasico de HRP en cuatro modulos. `src/hrp_clustering.py` calcula la matriz de distancia a partir de la correlacion ($d_{ij} = \sqrt{0.5(1 - \rho_{ij})}$), ejecuta clustering jerarquico single-linkage en NumPy puro y realiza la seriation cuasi-diagonal de la matriz. `src/hrp_allocator.py` contiene el asignador recursivo de biseccion por varianza inversa (`allocate_hrp_weights`) junto con el benchmark clasico de Markowitz Minimum-Variance (`allocate_sample_min_var`). `src/allocation_backtest.py` evalua out-of-sample volatilidad anualizada, Sharpe, CVaR diario al 95 % e HHI. `benchmarks/eval_hrp_allocation.py` es la suite de verificacion que valida el lift de la seriation en bloque diagonal, la pertenencia de los pesos al simplex unitario long-only y la reduccion de varianza y CVaR en regimenes de alta `q`.

No hay entrenamiento en el sentido de machine learning: los pesos se derivan analiticamente de la matriz de covarianzas estimada sobre la muestra. La innovacion tecnica destacable es la combinacion de HRP con verificacion out-of-sample de Tail-CVaR frente a Min-Var, ademas de la integridad criptografica del vault mediante `MANIFEST.json`.

## Capacidades

- Asignacion de carteras multi-activo mediante Hierarchical Risk Parity con pesos long-only sobre el simplex unitario.
- Clustering jerarquico aglomerativo single-linkage en NumPy puro, sin dependencias de scipy para el arbol.
- Cuasi-diagonalizacion (seriation) de la matriz de correlacion para agrupar activos correlacionados.
- Biseccion recursiva por varianza inversa (`allocate_hrp_weights`).
- Benchmark interno de Markowitz Minimum-Variance por muestra (`allocate_sample_min_var`).
- Evaluacion out-of-sample de volatilidad anualizada, ratio de Sharpe, CVaR diario al 95 % e indice HHI.
- Verificacion de integridad de ficheros mediante hashes SHA-256 en `MANIFEST.json`.
- Suite de verificacion ejecutable (`python benchmarks/eval_hrp_allocation.py`).
- No dispone de generacion de texto, vision, tool calling, agentes ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Construccion de carteras de asignacion de riesgo en produccion: usar `allocate_hrp_weights` sobre la matriz de covarianzas de los activos del universo para obtener pesos long-only estables sin invertir la matriz, evitando los pesos extremos tipicos de Min-Var.
- Investigacion academica reproducible: ejecutar `benchmarks/eval_hrp_allocation.py` para validar el lift de la seriation y la reduccion de varianza y CVaR frente a Min-Var y `1/N` en regimenes de alta `q`.
- Control de riesgo de cartera: calcular el CVaR diario al 95 % out-of-sample de una asignacion HRP para monitorizar la exposicion a cola antes de rebalancear.
- Comparativa de metodos de asignacion: usar `allocation_backtest.py` para contrastar HRP, Min-Var y equiponderacion (`1/N`) en Sharpe, volatilidad anualizada e HHI sobre la misma ventana out-of-sample.
- Screening de concentracion: emplear el indice HHI de la evaluacion para detectar carteras con pesos excesivamente concentrados y decidir si aplicar HRP como alternativa.
- Integracion en pipelines de investigacion cuantitativa: importar los modulos `hrp_clustering` y `hrp_allocator` como dependencia Python dentro de un backtest propio, aprovechando que el clustering esta implementado en NumPy puro.
- Auditoria de artefactos: verificar la integridad de los ficheros del vault con `MANIFEST.json` antes de incorporarlos a un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la suite de verificacion y las metricas que evalua (volatilidad anualizada, Sharpe, CVaR al 95 % e HHI), pero no incluye cifras numericas de resultados.

## Requisitos de hardware

- No aplica GPU: el vault es codigo Python con clustering en NumPy puro; la inferencia es ejecucion de scripts.
- CPU: cualquier maquina capaz de ejecutar NumPy; el coste dominante es el calculo de la matriz de covarianzas y el clustering sobre el numero de activos del universo.
- VRAM estimada: no disponible (no requiere GPU).
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica; cabe en cualquier CPU moderna.
- Opciones de despliegue: ejecucion directa con `python benchmarks/eval_hrp_allocation.py`; importacion como libreria Python en pipelines propios.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Criterio | At1uri/quant-hrp-risk-parity-vault | Implementaciones HRP de referencia (p. ej. librerias cuantitativas) | Optimizadores Markowitz clasicos |
|---|---|---|---|
| Tipo | Vault de codigo Python | Librerias Python | Librerias Python |
| Algoritmo | HRP + Min-Var + `1/N` | HRP | Min-Var, Max-Sharpe |
| Contexto | No aplica | No aplica | No aplica |
| Licencia | MIT | Variable segun proyecto | Variable segun proyecto |
| Verificacion integrada | Suite ejecutable + `MANIFEST.json` SHA-256 | No disponible | No disponible |
| Disponibilidad | Hugging Face | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal; las filas de parametros, contexto y cuantizacion no aplican.
- No se han publicado cifras de benchmarks ni resultados numericos de la suite de verificacion en la informacion disponible.
- El rendimiento de HRP depende de la calidad de la estimacion de la matriz de covarianzas; con muestras cortas o regimenes no estacionarios los pesos pueden degradarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso ni de revision por terceros.
- La licencia MIT permite uso comercial, pero no se especifican garantias ni soporte.
- No se indica compatibilidad con versiones concretas de Python ni de NumPy; conviene verificar el entorno antes de integrarlo.
- El vault no incluye datos de mercado: requiere que el usuario aporte su propia matriz de precios o covarianzas.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/quant-hrp-risk-parity-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/hrp-quasi-diagonal-risk-parity-studio
- Motor de asignacion: https://huggingface.co/At1uri/hrp-tail-cvar-allocation-engine
- Dataset de benchmarks de riesgo: https://huggingface.co/datasets/At1uri/hrp-multi-asset-risk-benchmarks
