# ATLASBIOINFO/PlantDNA-FM

## Resumen

PlantDNA-FM es un modelo fundacional de ADN vegetal desarrollado por ATLASBIOINFO, un consorcio academico vinculado al estudio de genomas de plantas. Se trata de un encoder Transformer bidireccional de 255 millones de parametros, construido sobre la arquitectura `EsmForMaskedLM` de Hugging Face, entrenado con modelado de nucleotidos enmascarados sobre genomas de 260 especies vegetales. Su ventana de contexto alcanza los 16.384 nucleotidos a resolucion de nucleotido unico, lo que permite capturar estructura genomica de largo alcance en genes completos y sus regiones flanqueantes.

El modelo resuelve un problema concreto de genetica funcional: priorizar variantes dentro de cada gen para estudios de asociacion de expresion (expGWAS) y fine-mapping en *Arabidopsis thaliana* y maiz. En lugar de recurrir a mutagenesis in silico, que exige recalcular el modelo para cada variante candidata, PlantDNA-FM extrae patrones de atencion en una sola pasada hacia delante por ventana, lo que segun los autores supone entre 30 y 118 veces menos tiempo de GPU a la misma longitud de contexto.

Es relevante ahora porque los modelos fundacionales de ADN estan pasando de la demostracion a la aplicacion practica en genomica de plantas, un ambito con menos recursos computacionales y datos anotados que la genomica humana. La licencia MIT y el formato estandar de `transformers` facilitan su adopcion tanto en pipelines academicos como industriales de mejora vegetal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (`EsmForMaskedLM`) |
| Parametros totales | 255.765.179 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.386 tokens (16.384 nucleotidos + `<cls>` y `<eos>`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card recomienda float32 para extraccion de atencion) |
| Idiomas soportados | no aplica (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas x cabezas | 36 x 12 (dimension de cabeza 64) |
| Dimension oculta / feed-forward | 768 / 3.072 (GELU) |
| Codificacion posicional | rotatoria (RoPE, theta = 10.000) |
| Tokenizacion | nucleotido unico; vocabulario `<cls> <pad> <eos> <unk> A T C G N <mask>` |
| Dropout | ninguno; embeddings de entrada y salida atados |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

PlantDNA-FM es un Transformer encoder bidireccional con 36 capas y 12 cabezas de atencion, dimension oculta de 768 y feed-forward de 3.072 con activacion GELU. Usa codificacion posicional rotatoria (RoPE) con theta de 10.000, lo que le permite generalizar a secuencias de hasta 16.384 nucleotidos. La tokenizacion es de nucleotido unico, con un vocabulario de 10 simbolos que incluye los cuatro bases canonicas, `N` para bases ambiguas y los tokens especiales `<cls>`, `<pad>`, `<eos>`, `<unk>` y `<mask>`. No hay dropout y los embeddings de entrada y salida estan atados.

El preentrenamiento se realizo con modelado de nucleotidos enmascarados (masked nucleotide modelling): en cada secuencia se selecciona el 15% de las posiciones A/C/G/T, de las cuales el 80% se reemplaza por `<mask>`, el 10% por un nucleotido aleatorio y el 10% se deja intacto; la perdida es entropia cruzada sobre las posiciones seleccionadas y las mascaras se remuestrean en cada paso. El corpus comprende genes anotados con al menos un transcrito con exones, mas 10 kb de secuencia flanqueante a cada lado, procedentes de ensamblajes genomicos de 260 especies vegetales: 116 genomas de Ensembl Plants release 60, 9 adicionales de la release 63 y 135 especies de NCBI RefSeq. Se elimino un 5% de ventanas como conjunto de validacion, se descartaron ventanas con mas del 10% de `N` y duplicados intra e inter-ensamblaje, y las ventanas se escribieron en la direccion de transcripcion. El entrenamiento se hizo en dos etapas con ventanas crecientes, la final sobre 16.384 nucleotidos, con AdamW (beta1 = 0,9, beta2 = 0,98, epsilon = 1e-6, weight decay 0,01), calentamiento lineal y decaimiento coseno, recorte de gradiente a 1,0 y precision mixta bfloat16.

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de ADN: predice nucleotidos enmascarados a partir del contexto, lo que permite obtener representaciones contextuales de cada posicion.
- Extraccion de mapas de atencion a resolucion de nucleotido unico sobre ventanas de hasta 16 kb, utilizables como prior para priorizar variantes.
- Soporte de secuencias de hasta 16.384 nucleotidos, suficiente para genes completos con regiones flanqueantes de 10 kb.
- Capacidad de servir como prior en estudios de asociacion de expresion (expGWAS) y fine-mapping de variantes causales en *Arabidopsis thaliana* y maiz.
- Inferencia de bajo coste para priorizacion de variantes: una sola pasada por ventana frente a la mutagenesis in silico, con 30 a 118 veces menos tiempo de GPU segun los autores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representacion genomica, no un modelo conversacional.
- No soporta vision, audio ni capacidades multilingues en el sentido de lenguaje natural.

## Casos de uso

- Fine-mapping de variantes en estudios expGWAS: el modelo genera un prior de atencion por gen que se usa para ordenar variantes candidatas antes del analisis estadistico, reduciendo el espacio de busqueda en *Arabidopsis* y maiz. Es adecuado porque su ventana de 16 kb cubre el cuerpo del gen y sus flancos regulatorios.
- Priorizacion de variantes en programas de mejora vegetal: en cultivos con genoma de referencia disponible, se puede calcular el prior de atencion para genes de interes agronomico y seleccionar variantes candidatas antes de validacion experimental, abaratando el cribado.
- Anotacion funcional de regiones regulatorias: las representaciones contextuales del modelo permiten identificar posiciones con alta atencion desde exones, que suelen corresponder a elementos regulatorios o sitios de union relevantes.
- Analisis de conservacion y variacion en paneles de especies: al haberse entrenado sobre 260 especies, el modelo puede emplearse para comparar patrones de atencion entre ortólogos y detectar regiones funcionalmente restringidas.
- Preentrenamiento base para tareas downstream de genomica vegetal: el checkpoint puede afinarse con cabeza de clasificacion o regresion para prediccion de expresion, splicing o efecto de variantes en especies concretas.
- Aceleracion de pipelines de mutagenesis in silico: en lugar de recalcular el modelo para cada variante, se extrae el prior en una pasada y se usa como filtro previo, lo que reduce el coste computacional en estudios a escala de genoma completo.
- Investigacion en modelos fundacionales de ADN: sirve como referencia para comparar arquitecturas encoder bidireccionales frente a modelos autoregresivos en tareas genomicas de plantas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la comparacion de coste computacional frente a mutagenesis in silico (30 a 118 veces menos tiempo de GPU a la misma longitud de contexto), sin tablas de metricas como MMLU, HumanEval o GSM8K, que por otra parte no aplican a un modelo genomico.

## Requisitos de hardware

- VRAM estimada para inferencia: una ventana de 16 kb en float32 requiere aproximadamente 12 GB de GPU, segun la model card. Para secuencias mas cortas el consumo se reduce proporcionalmente al cuadrado de la longitud por la atencion.
- GPU recomendadas: A100 de 40 GB o 80 GB, H100, o GPUs consumer con al menos 16 GB para ventanas de 16 kb en float32. Una RTX 4090 (24 GB) es suficiente para ventanas completas en float32.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas para ventanas de 16 kb; con ventanas mas cortas (por ejemplo 4 kb) bastaria con 8-12 GB.
- Opciones de despliegue: `transformers` con PyTorch (probado con PyTorch 2.10 y transformers 5.9); el paquete `PlantDNA-Finemapping` para extraccion de atencion y construccion del prior. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos de lenguaje.
- Latencia y throughput: no disponibles de forma absoluta; la model card solo indica la ganancia relativa de 30 a 118 veces frente a mutagenesis in silico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantDNA-FM | 255,8 M | 16.384 nt | Encoder de ADN vegetal, fill-mask | MIT | Hugging Face |
| Nucleotide Transformer (InstaDeep) | 500 M - 2,5 B | 1.000 - 12.000 nt | Encoder de ADN multi-especie | CC-BY-NC-SA (segun version) | Hugging Face |
| DNABERT-2 | ~117 M | 512 nt (efectivo) | Encoder de ADN humano | MIT | Hugging Face |
| ESM-2 (Meta) | 8 M - 15 B | 1.024 aa | Modelo de proteinas | MIT (segun version) | Hugging Face |

La comparacion con modelos de proteinas como ESM-2 no es directa porque operan sobre secuencias de aminoacidos, pero comparten la arquitectura base. Frente a DNABERT-2 y Nucleotide Transformer, PlantDNA-FM se distingue por su contexto de 16 kb y por estar entrenado exclusivamente con genomas vegetales, lo que lo hace mas especifico para plantas aunque potencialmente menos generalista en otros reinos.

## Limitaciones y advertencias

- Solo acepta secuencias en mayusculas: las bases en minuscula se tokenizan como `<unk>` sin lanzar error, lo que puede producir resultados silenciosamente incorrectos si no se convierte la entrada con `seq.upper()`.
- Los codigos IUPAC distintos de A/T/C/G/N deben reemplazarse por `N`; de lo contrario se generan tokens desconocidos.
- Es un modelo de enmascarado y representacion, no generativo ni conversacional: no produce texto, no razona y no soporta instrucciones.
- El prior de atencion esta validado en *Arabidopsis thaliana* y maiz; su transferencia a otras especies, aunque plausible por el entrenamiento multi-especie, no esta documentada en la informacion disponible.
- Riesgo de sesgo de composicion del corpus: el entrenamiento se limita a genes anotados con transcritos con exones y a 260 especies, con posible sobrerrepresentacion de especies modelo y cultivos.
- Las ventanas se escribieron en la direccion de transcripcion; usar la hebra opuesta o secuencias no transcritas puede degradar la calidad del prior.
- La extraccion de atencion debe hacerse con el paquete oficial `PlantDNA-Finemapping`; reimplementar la lectura de atencion puede producir resultados distintos a los publicados.
- Licencia MIT permite uso comercial, pero el paper esta marcado como "submitted" y no consta revision por pares en la informacion disponible.
- No se han publicado benchmarks estandar, por lo que la evaluacion comparativa con otros modelos genomicos queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ATLASBIOINFO/PlantDNA-FM
- Codigo de extraccion de atencion, construccion del prior y fine-mapping: https://github.com/atlasbioinfo/PlantDNA-Finemapping
- DOI asociado: doi:10.57967/hf/12068
- Ensembl Plants: https://plants.ensembl.org
- NCBI RefSeq: https://www.ncbi.nlm.nih.gov/refseq/
