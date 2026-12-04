# Carbon787/coilstellaration-variable-latent8-flow-lm-retry-1

## Resumen

Coilstellaration-variable-latent8-flow-lm-retry-1 es un modelo generativo especializado en el diseno de bobinas para reactores de fusion de tipo stellarator. Lo desarrolla el usuario Carbon787 y se distribuye bajo licencia MIT en formato ONNX. No es un modelo de lenguaje: es un generador condicional de geometrias de bobinas y corrientes relativas que, dada una frontera de plasma, cuatro requisitos fisicos, una periodicidad de campo y un numero de bobinas, produce un conjunto de bobinas candidato.

Tecnicamente combina un VAE condicional que comprime un coilset completo en ocho coordenadas latentes con un modelo de flow matching condicional que aprende las medias posteriores normalizadas del VAE congelado. La generacion se completa con un decodificador VAE y un refinamiento numerico mediante Levenberg-Marquardt (hasta 241 iteraciones en el primer intento). Si la comprobacion fisica densa de frontera detecta una relacion de restriccion peor que uno, se realiza un segundo muestreo gaussiano independiente con hasta 181 iteraciones LM y se devuelve el punto final con menor ratio estimado.

Es relevante porque aborda un problema de ingenieria inversa en fisica de plasmas con un pipeline hibrido aprendizaje profundo mas optimizacion numerica, y porque su evaluacion se realizo sobre un conjunto de validacion disjunto por frontera (6.116 ejemplos) y un conjunto estratificado adicional de 51 casos con 17 combinaciones de periodicidad de campo y numero de bobinas, alcanzando 48 aprobaciones estrictas en ese ultimo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE condicional (latente 8D) + flow matching condicional + refinamiento Levenberg-Marquardt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo fisico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se compone de tres piezas. Un VAE condicional codifica un coilset completo en ocho coordenadas latentes; sus objetivos de reconstruccion enmascarada son las diferencias entre hilos de referencia alineados en fase y hilos circulares dependientes de la frontera, hasta orden de Fourier seis. Sobre las medias posteriores normalizadas del VAE congelado se entrena un flow matching condicional. La decodificacion aplica 16 pasos de Euler y el decodificador VAE, y la correccion decodificada se suma a la referencia circular antes del refinamiento Levenberg-Marquardt.

El entrenamiento uso el split oficial de entrenamiento del dataset proxima-fusion/coilstellaration, con 145.164 ejemplos de ajuste y 6.116 ejemplos de validacion disjuntos por frontera para seleccion. La regla de dos intentos con vectores gaussianos fijos se verifico en 51 casos adicionales del lado de entrenamiento que cubren 17 combinaciones de periodicidad de campo y numero de bobinas, con 48 aprobaciones estrictas. La geometria circular, los bucles LM y las comprobaciones de frontera se adaptan del modelo base a-hernandez/coilstellaration-net-lm (MIT); el VAE y el flow se entrenaron especificamente para esta entrega. No se usaron ejemplos ni puntuaciones de evaluacion oficial para ajuste, seleccion de checkpoint ni tuning.

## Capacidades

- Generacion de geometrias de bobinas y corrientes relativas a partir de una frontera de plasma dada.
- Soporte de ambas pistas oficiales del benchmark CoilStellaration.
- Condicionamiento sobre cuatro requisitos fisicos, periodicidad de campo y numero de bobinas requerido.
- Compresion de un coilset completo en un espacio latente de ocho dimensiones.
- Refinamiento numerico determinista mediante Levenberg-Marquardt con comprobacion fisica de frontera.
- Mecanismo de reintento aprendido: segundo muestreo gaussiano independiente con seleccion del endpoint de menor ratio de restriccion estimado.
- No dispone de tool calling, capacidades de agente, vision, audio ni soporte multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Optimizacion de bobinas en diseno de stellarators: dado un contorno de plasma y restricciones de campo, el modelo propone coil sets candidatos que luego se validan con codigo fisico externo.
- Generacion de configuraciones iniciales para simulaciones de equilibrio: el pipeline VAE mas LM produce geometrias de partida que reducen el coste de optimizacion posterior en codigos de equilibrio magnetohidrodinamico.
- Exploracion de espacio de diseno: el muestreo del flow latente permite barrer familias de coil sets con distinta periodicidad de campo y numero de bobinas para estudiar compromisos entre requisitos.
- Filtrado previo en pipelines de evaluacion: la comprobacion fisica densa de frontera actua como filtro barato antes de lanzar simulaciones costosas, descartando candidatos con ratio de restriccion superior a uno.
- Benchmarking de metodos generativos en fisica de plasmas: sirve como referencia reproducible (ONNX, MIT) para comparar VAE mas flow frente a optimizacion puramente numerica en CoilStellaration.
- Prototipado rapido en entornos con recursos limitados: al exportarse a ONNX, puede ejecutarse en CPU o GPU de consumo sin pila de entrenamiento, integrandose en herramientas de diseno asistido.
- Investigacion en flow matching aplicado a dominios cientificos: el codigo y los pesos permiten estudiar la combinacion de modelos generativos con refinamiento Levenberg-Marquardt en problemas con restricciones duras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta 48 aprobaciones estrictas sobre 51 casos de un conjunto estratificado del lado de entrenamiento (17 combinaciones de periodicidad de campo y numero de bobinas); no se proporcionan puntuaciones del benchmark oficial de CoilStellaration.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y no se detalla el tamano de los pesos.
- GPU recomendadas: no disponible; al ser un modelo ONNX de dominio cientifico, es probable que quepa en GPU de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del numero de iteraciones LM (hasta 241 en el primer intento y 181 en el segundo) y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Carbon787/coilstellaration-variable-latent8-flow-lm-retry-1 | VAE + flow matching + LM | no disponible | no aplica | MIT | ONNX | Dos intentos con seleccion por ratio de restriccion |
| a-hernandez/coilstellaration-net-lm | Modelo base (geometria circular + LM) | no disponible | no aplica | MIT | no disponible | Origen de la geometria circular, bucles LM y comprobaciones de frontera |
| Otros modelos de CoilStellaration | no disponible | no disponible | no aplica | no disponible | no disponible | No se dispone de informacion sobre alternativas comparables |

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un modelo de lenguaje ni un asistente general; solo genera coil sets bajo el esquema CoilStellaration.
- Resultados de validacion limitados: las 48 aprobaciones estrictas sobre 51 casos corresponden a un conjunto estratificado pequeno del lado de entrenamiento, no al benchmark oficial.
- Dependencia del refinamiento numerico: el rendimiento final depende en gran medida de las iteraciones Levenberg-Marquardt y de la comprobacion fisica de frontera, no solo del componente aprendido.
- Vectores gaussianos fijos: los dos muestreos gaussianos estan fijados y almacenados internamente, lo que limita la diversidad de salidas mas alla de esos dos intentos.
- Sin datos de sesgo: al no ser un modelo linguistico, no aplican sesgos de lenguaje, pero no se documentan sesgos fisicos ni sesgos del dataset de entrenamiento.
- Riesgo de alucinacion fisica: como todo modelo generativo, puede producir geometrias que violen restricciones; la comprobacion densa de frontera es obligatoria antes de usar un resultado.
- Restricciones de licencia: MIT permite uso comercial, pero la geometria circular y los bucles LM derivan del modelo base de a-hernandez, tambien MIT; conviene conservar los avisos de atribucion.
- Sin garantias de produccion: no hay informacion sobre latencia, robustez fuera de distribucion ni validacion en configuraciones de campo no cubiertas por el conjunto estratificado.
- Idiomas y contexto: no aplica; no debe evaluarse como modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Carbon787/coilstellaration-variable-latent8-flow-lm-retry-1
- Modelo base: https://huggingface.co/a-hernandez/coilstellaration-net-lm
- Revision del modelo base citada: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
