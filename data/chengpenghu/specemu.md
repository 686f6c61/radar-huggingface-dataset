# ChengpengHu/SpecEmu

## Resumen

SpecEmu (Spectral Ensemble Emulator) es un conjunto de pesos publicados por ChengpengHu que implementa un metodo de post-entrenamiento para generar ensamblados conformacionales de proteinas condicionados por medidas experimentales en disolucion. En lugar de entrenar de cero un generador, SpecEmu anade controladores ligeros (adaptadores de unos 5,6 a 5,9 millones de parametros) sobre backbones generativos de proteinas congelados como BioEmu-2, BioEmu-1 o IDPFold2, y ajusta esos controladores para reproducir promedios de ensamblado medidos por SAXS y por desplazamientos quimicos de NMR de backbone.

El repositorio no redistribuye los pesos de los backbones de terceros, solo los controladores entrenados y un operador diferenciable de desplazamientos quimicos de NMR denominado cs-forward-v3. El interes practico esta en que permite incorporar de forma directa datos de SAXS y NMR en la generacion de ensamblados sin reentrenar el modelo base, y permite componer ambas modalidades de forma conjunta sin reentrenamiento adicional.

El repo ocupa 0,2 GB, incluye checkpoints en `bf16` y `fp32` con `state_dict` EMA, configuraciones YAML por directorio y scripts de muestreo en un repositorio de codigo asociado en GitHub. La licencia es MIT, lo que facilita su reutilizacion, aunque las condiciones de uso de los backbones dependen de sus respectivas licencias upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores controladores sobre backbones generativos de proteinas congelados (BioEmu-2 con EDM atomico completo, BioEmu-1 con difusion de marcos SE(3), IDPFold2 con rectified flow sobre C-alfa); operador forward de NMR basado en tripletes locales |
| Parametros totales | ~5,6M-5,9M por controlador (no disponible el desglose exacto por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en `bf16` para BioEmu-2 y `fp32` para BioEmu-1, IDPFold2 y el operador forward) |
| Idiomas soportados | No disponible (modelo de biologia estructural, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | `state_dict` de PyTorch (`.pt`) con EMA en `bf16` o `fp32`, acompanado de `config.yaml` |

## Arquitectura y entrenamiento

SpecEmu es un esquema de post-entrenamiento sobre generadores de ensamblados de proteinas congelados. Los controladores son adaptadores ligeros de ~5,6M-5,9M de parametros que se ajustan para que la distribucion generada por el backbone, al pasar por un operador forward diferenciable, reproduzca los promedios de ensamblado observados experimentalmente. Se cubren dos modalidades: dispersion de rayos X a bajo angulo en disolucion (SAXS) y desplazamientos quimicos de backbone por NMR en disolucion.

Los checkpoints disponibles cubren tres backbones: BioEmu-2 con EDM atomico completo (controladores de ~11,2-11,3 MB en `bf16`), BioEmu-1 con difusion de marcos SE(3) (~22,2 MB en `fp32`) y IDPFold2 con rectified flow sobre C-alfa (~21,5 MB en `fp32`). El operador forward de NMR, `cs-forward-v3`, pesa ~0,35 MB en `fp32` y modela desplazamientos quimicos a partir de tripletes locales. Para SAXS y NMR se publican tres semillas por backbone en el caso de BioEmu-2 (20261129, 20261130 y 20261131). Los scripts permiten ademas composicion multimodal SAXS + NMR CS (`--method joint`) sin reentrenamiento adicional, combinando los dos controladores y el operador forward. No hay informacion disponible sobre volumen de datos de entrenamiento, composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de ensamblados conformacionales de proteinas condicionados por datos de SAXS en disolucion sobre BioEmu-2, BioEmu-1 e IDPFold2.
- Generacion de ensamblados condicionados por desplazamientos quimicos de backbone de NMR en disolucion sobre BioEmu-2.
- Composicion multimodal SAXS + NMR CS sin reentrenamiento, mediante el flag `--method joint`.
- Operador forward diferenciable de desplazamientos quimicos de NMR (`cs-forward-v3`) basado en tripletes locales, utilizable para calculo y optimizacion de ajuste experimental.
- Muestreo por lotes de fotogramas (`--frames 256`, `--group-size 8`) con parametros de equilibrado configurables (`--equilibration-sigma`, `--equilibration-steps`).
- Reproducibilidad mediante semillas explicitas en los nombres de checkpoint.
- No dispone de capacidades de lenguaje, vision por imagen natural, tool calling ni razonamiento conversacional.

## Casos de uso

- Refinamiento de ensamblados de proteinas contra curvas de SAXS: cargando un `.npz` con la curva experimental y un controlador `bioemu2-saxs`, el modelo genera un ensamblado que reproduce el promedio medido, sin reentrenar el backbone.
- Integracion de medidas de NMR en disolucion en el modelado de estados conformacionales: usando los controladores `bioemu2-cs` junto con `cs-forward-v3` para ajustar el ensamblado a los desplazamientos quimicos de backbone observados.
- Modelado conjunto de SAXS y NMR en un unico muestreo: el modo `--method joint` permite combinar ambas fuentes de datos experimentales para obtener un ensamblado consistente con las dos, lo que es relevante cuando se dispone de datos complementarios del mismo sistema.
- Evaluacion de heterogeneidad conformacional en proteinas flexibles: la generacion de 256 fotogramas por defecto permite caracterizar poblaciones conformacionales en lugar de una estructura unica, y comparar la dispersion generada con la observada experimentalmente.
- Validacion de protocolos con backbones alternativos: al existir controladores para BioEmu-2, BioEmu-1 e IDPFold2, se puede comparar la respuesta al condicionamiento por SAXS entre generadores basados en EDM atomico completo, difusion SE(3) y rectified flow sobre C-alfa.
- Reproduccion de experimentos en investigacion estructural: los checkpoints con semillas explicitas y los `config.yaml` adjuntos permiten replicar resultados concretos de generacion condicionada para estudios de comparacion o publicacion.
- Desarrollo de operadores forward para NMR: el `cs-forward-v3` es un modulo independiente que puede integrarse en pipelines propios de ajuste o evaluacion de desplazamientos quimicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para los controladores: los pesos de los controladores son pequenos (~11,2-22,2 MB en disco), pero el coste dominante es el backbone congelado (BioEmu-2, BioEmu-1 o IDPFold2), cuyos requisitos no estan documentados en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; depende del backbone utilizado y del numero de fotogramas generados simultaneamente.
- Cabida en GPU de consumo: no disponible. Los controladores por si solos caben en cualquier GPU, pero la inferencia completa requiere cargar el backbone.
- Opciones de despliegue: scripts propios del repositorio de codigo (`scripts/sample_bioemu2.py`) con `--frames`, `--group-size` y parametros de equilibrado; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de biologia estructural.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del modulo publicado | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecEmu (controladores) | Adaptadores de condicionamiento experimental para generadores de ensamblados | ~5,6M-5,9M por controlador | No aplica | MIT | Repo de Hugging Face, backbones no redistribuidos |
| BioEmu-2 (backbone upstream) | Generador de ensamblados con EDM atomico completo | No disponible | No aplica | No disponible | Requiere descarga desde la release upstream |
| BioEmu-1 (backbone upstream) | Generador de ensamblados con difusion de marcos SE(3) | No disponible | No aplica | No disponible | Requiere descarga desde la release upstream |
| IDPFold2 (backbone upstream) | Generador de ensamblados con rectified flow sobre C-alfa | No disponible | No aplica | No disponible | Requiere descarga desde la release upstream |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos de los backbones (`BioEmu-2`, `BioEmu-1`, `IDPFold2`, `cg2all`) no se distribuyen en este repositorio y deben obtenerse de sus releases upstream, con las condiciones de licencia que cada uno imponga.
- La licencia MIT cubre los controladores y el operador forward publicados aqui, pero no necesariamente los backbones; el uso comercial del sistema completo depende de los terminos upstream.
- El nombre del repositorio indica un modelo de biologia estructural, no un modelo de lenguaje: no debe esperarse soporte de texto, dialogo ni generacion linguistica.
- No hay informacion sobre sesgos, dominios de aplicacion validados (tipos de proteina, rangos de pH o temperatura, calidad de los datos experimentales de entrada) ni sobre los errores típicos del condicionamiento por SAXS o NMR.
- No se documentan requisitos de hardware ni tiempos de ejecucion; el coste de inferencia puede ser alto porque arrastra el backbone completo, independientemente de que los controladores sean pequenos.
- El repositorio es muy reciente (creado el 2026-12-31) y con 0 descargas en el momento de la ficha, por lo que no existe evidencia comunitaria de uso en produccion.
- No se especifica la compatibilidad de los checkpoints con versiones futuras del codigo o de los backbones; dependen de la API del repositorio `Youzhuqinghuan/SpecEmu`.

## Enlaces

- Hugging Face: https://huggingface.co/ChengpengHu/SpecEmu
- Codigo: https://github.com/Youzhuqinghuan/SpecEmu
- Paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
