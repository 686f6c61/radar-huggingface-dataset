# lab-cosmo/pet-spectra

## Resumen

PET-spectra es una familia de modelos de potencial interatómico (machine learning interatomic potentials, MLIP) desarrollada por lab-cosmo (Laboratory for Computational Science, EPFL) para predecir propiedades de respuesta molecular que intervienen en espectros vibracionales y de RMN: momentos dipolares, polarizabilidades y tensores de apantallamiento nuclear. A diferencia de los modelos de energía y fuerzas, aquí el objetivo es la respuesta electrónica a perturbaciones externas, lo que permite calcular intensidades IR y Raman, así como desplazamientos químicos de RMN, sin recurrir a cálculos DFT de referencia en cada evaluación.

Los modelos se basan en la arquitectura point-edge transformer (PET), un transformer de grafos atómicos que en esta variante se entrena sin equivarianza rotacional impuesta por construcción: la simetría se aprende a partir de los datos en lugar de codificarse en la arquitectura. Se distribuyen dos familias de checkpoints: PET-spectra-SPICE-α (dipolo y polarizabilidad, entrenado sobre 1,66 M de conformeros moleculares con referencias ωB97M-D3(BJ)/def2-TZVPPD) y PET-spectra-ShiftML (tensores de apantallamiento GIAO PBE0/cc-pVTZ sobre moléculas orgánicas con H, C, N, O, F, Na, Mg, P, S, Cl y Ca).

El modelo es relevante porque traslada el paradigma de los MLIP a propiedades espectroscópicas de respuesta, tradicionalmente costosas de calcular, y lo hace con checkpoints exportables a metatomic e integrables en ASE. La familia ShiftML incluye además un ensemble profundo de ocho miembros (semillas 0-7) en los tamaños PET-M y PET-L, lo que permite estimar incertidumbre en las predicciones de apantallamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point-edge transformer (PET) sin equivarianza rotacional impuesta, con cabezas por bloque |
| Parametros totales | no disponible (tamanos XS, S, M, L; no se publican recuentos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo atomistico, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo cientifico, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints de metatrain (.ckpt), exportables a metatomic (.pt) |
| Tamano del repositorio | 3,5 GB |
| Framework de entrenamiento | metatrain (commit 561e3dd o posterior) |
| Salidas | mtt::total_dipole, mtt::polarizability, mtt::shielding_tensor |

## Arquitectura y entrenamiento

La arquitectura PET (point-edge transformer) opera sobre grafos atomísticos donde los nodos son atomos y las aristas representan pares de atomos vecinos, procesados mediante bloques de atencion. La innovacion principal del trabajo (Abbott et al., arXiv:2610.31183) es que el modelo no impone equivarianza rotacional por construccion: las propiedades tensoriales se aprenden de los datos, lo que reduce el coste computacional de las capas equivariantes y permite una mayor flexibilidad en la representacion de propiedades de distinto rango tensorial (vectores como el dipolo y tensores de rango 2 como la polarizabilidad o el apantallamiento). Cada bloque incorpora cabezas especificas para las propiedades objetivo.

PET-spectra-SPICE-α se entrena sobre 1,66 M de conformeros moleculares del dataset SPICE-α, con dipolos y polarizabilidades calculados a nivel ωB97M-D3(BJ)/def2-TZVPPD, aprendidos conjuntamente en una sola pasada. PET-spectra-ShiftML se entrena sobre el dataset ShiftML-molecules con tensores de apantallamiento GIAO PBE0/cc-pVTZ de moléculas organicas aisladas. Los checkpoints publicados contienen unicamente los pesos de la mejor epoca, sin estado del optimizador, y sus predicciones coinciden con las del paper con una diferencia relativa de 1e-7. La familia ShiftML se distribuye como ensemble profundo de ocho miembros (semillas 0-7) en tamanos M y L, donde la prediccion del ensemble es la media de los miembros.

## Capacidades

- Prediccion de momento dipolar total molecular (mtt::total_dipole) como suma de vectores atomicos, en e·Å.
- Prediccion de polarizabilidad molecular (mtt::polarizability) con componentes esfericos λ=0 y λ=2, en e·Å²·V⁻¹.
- Prediccion de tensores de apantallamiento nuclear (mtt::shielding_tensor) por atomo, en ppm.
- Calculo de intensidades IR y Raman mediante derivadas por diferencias finitas del dipolo y la polarizabilidad a lo largo de los modos normales.
- Estimacion de incertidumbre en apantallamientos mediante ensemble de ocho miembros (ShiftML M y L).
- Exportacion a metatomic e integracion con ASE mediante MetatomicCalculator.
- Soporte de elementos quimicos: H, C, N, O, F, Na, Mg, P, S, Cl y Ca (familia ShiftML).
- No soporta generacion de texto, tool calling, agentes ni capacidades linguisticas: es un modelo cientifico de propiedades fisicas.

## Casos de uso

- Prediccion de espectros IR de moleculas organicas: el modelo calcula el dipolo en geometrias desplazadas a lo largo de los modos normales y, por diferencias finitas, obtiene las intensidades IR sin necesidad de calculos DFT en produccion.
- Prediccion de espectros Raman: la polarizabilidad predicha permite derivar las intensidades Raman a partir de las derivadas de la polarizabilidad respecto a las coordenadas normales, util en caracterizacion de materiales y control de calidad quimico.
- Asignacion de espectros de RMN: el tensor de apantallamiento por atomo permite predecir desplazamientos quimicos de moleculas organicas con H, C, N, O, F, Na, Mg, P, S, Cl y Ca, acelerando la asignacion estructural en quimica organica.
- Cribado virtual de candidatos: al ser un modelo de grafos atomisticos con inferencia rapida, permite filtrar bibliotecas de moleculas por sus propiedades espectroscopicas antes de recurrir a DFT.
- Estimacion de incertidumbre en RMN: el ensemble de ocho miembros de ShiftML-M y ShiftML-L permite cuantificar la dispersion de las predicciones de apantallamiento, util para decidir que moleculas requieren validacion DFT.
- Integracion en pipelines de quimica computacional: la exportacion a metatomic y el uso desde ASE permiten insertar el modelo en flujos existentes de dinamica molecular y analisis espectroscopico.
- Analisis conformacional: dado que SPICE-α contiene 1,66 M de conformeros, el modelo puede evaluar como varian el dipolo y la polarizabilidad entre conformeros de una misma molecula.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 3,5 GB e incluye los checkpoints de todas las variantes y los ocho miembros del ensemble.
- GPU recomendadas: no disponible; al ser un modelo de grafos atomisticos de tamano moderado, es probable que quepa en GPU consumer, pero no se confirma en la documentacion.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: metatrain (commit 561e3dd o posterior) para carga de checkpoints; exportacion a metatomic y uso desde ASE con MetatomicCalculator.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de prediccion de propiedades de respuesta espectroscopica.

## Limitaciones y advertencias

- Los modelos PET-spectra-SPICE-α estan entrenados con referencias ωB97M-D3(BJ)/def2-TZVPPD y los ShiftML con GIAO PBE0/cc-pVTZ; las predicciones heredan el sesgo del nivel de teoria de referencia y no sustituyen a calculos de mayor nivel cuando se requiere precision absoluta.
- El dominio quimico esta acotado por los datos de entrenamiento: SPICE-α cubre conformeros moleculares y ShiftML-molecules se limita a moleculas organicas aisladas con H, C, N, O, F, Na, Mg, P, S, Cl y Ca; no se garantiza generalizacion a otros elementos, entornos condensados o fases periodicas.
- Los checkpoints contienen solo los pesos de la mejor epoca, sin estado del optimizador; no son reanudables para fine-tuning directo.
- La exportacion requiere metatrain desde el commit 561e3dd; versiones anteriores pueden no cargar los checkpoints correctamente.
- Las salidas se expresan en base esferica (componentes λ), lo que exige conversion a forma cartesiana para su interpretacion; un error en la conversion produce resultados fisicamente incorrectos.
- Las intensidades IR y Raman requieren derivadas por diferencias finitas de las predicciones, lo que anade coste y sensibilidad al desplazamiento elegido.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin garantia; no se especifican restricciones adicionales.
- No se documentan sesgos ni riesgos de alucinacion en el sentido linguistico, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lab-cosmo/pet-spectra
- Paper: https://arxiv.org/abs/2610.31183
- metatrain: https://github.com/metatensor/metatrain
- Dataset SPICE-α: https://doi.org/10.5281/zenodo.19205036
- Paper ShiftML-molecules: https://doi.org/10.1021/acs.jpclett.6c02955
