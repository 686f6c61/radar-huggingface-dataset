# hanw98/cognate

## Resumen
COGNATE es un modelo de lenguaje inmunológico recíproco presentado en el artículo "Unifying TCR–pMHC modeling through reciprocal generation", alojado por el usuario hanw98 en Hugging Face. A diferencia de los modelos de lenguaje generalistas, COGNATE modela las dos direcciones de la interacción entre el receptor de células T (TCR) y el complejo péptido-HLA (pMHC): la generación condicionada de la cadena CDR3β a partir de HLA y péptido, y la generación condicionada del péptido a partir de HLA y CDR3β. El repositorio contiene únicamente el checkpoint en PyTorch (`checkpoint.pth`) y los ficheros de configuración del modelo, no una model card con especificaciones de arquitectura o datos de entrenamiento.

El modelo está pensado para investigación en inmunología computacional y biología estructural, no como un LLM de propósito general. Su relevancia radica en que unifica dos tareas tradicionalmente tratadas por separado (predicción de especificidad TCR-pMHC y diseño/generación de péptidos), lo que permite razonar de forma bidireccional sobre las restricciones de la percepción antigénica de las células T. El tamaño del repositorio es de 2,9 GB y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint PyTorch; la configuración está en `configs/model.yaml`, no incluida en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias biológicas, no de texto natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint.pth`) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo. La model card indica que el checkpoint acompaña a un artículo sobre modelado recíproco TCR-pMHC y que la arquitectura se describe en `configs/model.yaml`, fichero que no se ha proporcionado. El uso del checkpoint requiere además el modelo base ESM-2 (`facebook/esm2_t33_650M_UR50D`), lo que sugiere que COGNATE se apoya en representaciones de proteínas preentrenadas de ESM-2 para codificar secuencias de aminoácidos.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas concretas más allá del planteamiento de generación recíproca en ambas direcciones (`P(CDR3β | HLA, peptide)` y `P(peptide | HLA, CDR3β)`).

## Capacidades
- Generación condicionada de la cadena CDR3β del TCR a partir de la secuencia de HLA y del péptido presentado.
- Generación condicionada del péptido a partir de la secuencia de HLA y de la cadena CDR3β.
- Modelado bidireccional de la interacción TCR-pMHC, que permite evaluar consistencia entre ambas direcciones.
- Trabajo con secuencias de aminoácidos (proteínas), no con texto natural.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se ha documentado modo de razonamiento (thinking), visión ni audio.

## Casos de uso
- Predicción de especificidad de TCR: dado un HLA y un péptido de interés, generar candidatos de CDR3β compatibles para priorizar clones de TCR en experimentos de validación.
- Diseño de péptidos presentados: dado un HLA y un TCR concreto, generar péptidos candidatos que puedan ser reconocidos, útil en el diseño de vacunas basadas en epítopos.
- Análisis de repertorios de TCR: usar la dirección `P(CDR3β | HLA, peptide)` para puntuar o filtrar secuencias de CDR3β observadas en datos de secuenciación de repertorio.
- Estudios de inmunogenicidad: evaluar de forma bidireccional la compatibilidad entre un péptido terapéutico y un HLA dado para anticipar respuestas T.
- Investigación en biología estructural: generar hipótesis sobre pares TCR-pMHC que luego se validan mediante modelado estructural o cristalografía.
- Benchmarking metodológico: servir como referencia para comparar enfoques de generación recíproca frente a predictores unidireccionales de unión TCR-pMHC.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 2,9 GB, lo que da una cota inferior del espacio en disco necesario para el checkpoint.
- VRAM estimada para inferencia: no disponible (depende de la arquitectura descrita en `configs/model.yaml`, no proporcionada).
- GPU recomendadas: no disponible. El requisito adicional de cargar ESM-2 (`esm2_t33_650M_UR50D`, unos 650 millones de parámetros) implica al menos varios GB de VRAM para el encoder de proteínas.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en GPUs con 16-24 GB de VRAM si el checkpoint es de tamaño moderado, pero no hay datos para afirmarlo.
- Opciones de despliegue: no se documentan servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama). El uso previsto es mediante el repositorio de código de PyTorch en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes para comparar COGNATE con alternativas concretas. En la literatura de modelado TCR-pMHC existen enfoques como NetTCR, TCRex o ERGO, pero la información proporcionada no incluye métricas ni especificaciones de COGNATE que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| COGNATE | no disponible | no disponible | MIT | Checkpoint en Hugging Face + código en GitHub |
| Alternativas TCR-pMHC | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card no documenta sesgos, tasas de alucinación ni límites de contexto o de idioma.
- Al ser un modelo de secuencias biológicas, cualquier uso fuera del dominio TCR-pMHC no está respaldado por evidencia.
- El checkpoint requiere el modelo base ESM-2 y el repositorio de código de GitHub para funcionar; no es un modelo autocontenido en el sentido de un LLM estándar.
- La licencia MIT permite uso comercial, pero la licencia del modelo base ESM-2 debe verificarse por separado antes de un despliegue comercial.
- No hay información sobre validación experimental de las secuencias generadas; cualquier resultado debe tratarse como hipótesis a validar en laboratorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/hanw98/cognate
- Repositorio de código: https://github.com/deconvolution-w/cognate
- Modelo base ESM-2: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Checkpoint: https://huggingface.co/hanw98/cognate/blob/main/checkpoint.pth
- Configuración del modelo: https://huggingface.co/hanw98/cognate/blob/main/configs/model.yaml
- Configuración de inferencia: https://huggingface.co/hanw98/cognate/blob/main/configs/inference.yaml
