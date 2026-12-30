# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF es una cuantizacion GGUF en Q8_0 realizada por el usuario Beer-Gut-Boomer a partir del modelo base Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) de la familia Qwen4 con 35B de parametros totales declarados en el nombre y aproximadamente 3B activos por token. La particularidad de esta version no es el modelo en si, sino el publico al que se dirige: GPU NVIDIA Pascal con nucleo GP102 y capacidad de computo sm_61 (Quadro P6000, Tesla P40, GTX 1080 Ti, Titan Xp), una arquitectura sin Tensor Cores de FP16/BF16 y con unidades DP4A INT8 de alto rendimiento.

El autor ha eliminado deliberadamente cualquier tensor BF16, FP16, de cuantizacion de tabla LUT (IQ*) o de ancho de bits impar (Q3_K, Q5_K), dejando un formato lineal Q8_0 con normas y routers en F32 para que el modelo cargue sin errores y sin caidas de rendimiento en sm_61. El paquete incluye tres artefactos: dos shards de pesos Q8_0 de 55,90 GiB en total, un sidecar de decodificacion especulativa DFlash2 en Q8_0 (0,40 GiB, K=7) y el proyector de vision mmproj en F16 (0,84 GiB).

El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad multimodal entrada-texto/imagen. La licencia es Apache 2.0 en el modelo base y en el drafter, aunque esta re-cuantizacion anade el aviso de "Uncensored" y el detalle tecnico de la optimizacion para Pascal. El repositorio ocupa 61,4 GB y acumula 4178 descargas con fecha de actualizacion de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | aproximadamente 3B (A3B en el nombre; no verificado) |
| Longitud de contexto | 81.920 tokens (contexto de trabajo documentado por el autor); 32.768 en modo think |
| Tipos de cuantizacion | Q8_0 lineal, con normas, routers y tensores SSM en F32; sidecar DFlash2 en Q8_0; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (2 shards principales + sidecar de decodificacion especulativa + mmproj) |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura MoE de la familia Qwen4, con 35B de parametros totales y aproximadamente 3B activos por token, lo que reduce mucho el coste por token activado frente a un denso del mismo tamano. El modelo base incorpora ademas componentes SSM segun la lista de tipos conservados en F32 durante la requantizacion, y un modo de razonamiento con etiquetas think limitado a un presupuesto de 32.768 tokens.

Esta version concreta no recoge datos de entrenamiento nuevos del autor: es una cuantizacion de la variante "Uncensored" de Qwen4-35B-A3B (qwen4exp segun la model card). La innovacion tecnica de esta release es la requantizacion lineal pura para sm_61, clasificada como Tier-1 ("Pascal Requant Only"): conversion directa a Q4_K, Q4_1, Q6_K y Q8_0 con normas y routers en F32, sin matriz de calibracion I-Matrix en FP64 ni adaptadores LoRA/DoRA. Se incluye como sidecar un drafter DFlash2 de decodificacion especulativa en Q8_0 con K=7, derivado de RadixArk/Qwen4-35B-A3B-Dflash2. El motor de inferencia multi-GPU sFNX procede de una fuente derivada de johnfink8/sfnx. No se documentan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multirrazo y multi-turno.
- Razonamiento matematico avanzado, con evaluacion declarada en AIME 2024.
- Generacion de codigo en varios lenguajes, evaluada con LiveCodeBench y una suite local.
- Capacidad multimodal de entrada texto e imagen (pipeline image-text-to-text), con proyector de vision mmproj incluido.
- Modo de razonamiento extendido con etiquetas think y presupuesto de hasta 32.768 tokens.
- Decodificacion especulativa mediante el sidecar DFlash2 (K=7), pensada para acelerar la generacion sobre Pascal.
- Contexto amplio de hasta 81.920 tokens declarado por el autor.
- Uso orientado a GPU Pascal GP102 con unidades DP4A INT8 y sin Tensor Cores FP16/BF16.
- Soporte de tool calling, function calling y comportamiento de agente: no disponible explicitamente en la informacion proporcionada.
- Capacidades de audio u otras modalidades distintas de imagen y texto: no disponibles.

## Casos de uso

- Estaciones de trabajo con Quadro P6000 o Tesla P40: el modelo esta requantizado para cargar y ejecutarse en sm_61 sin tensores BF16/FP16 y sin tablas LUT, de modo que un equipo de GPU heredada puede servir un MoE de 35B sin recurrir a hardware Ampere o superior.
- Asistencia y analisis de codigo en local: la capacidad de generacion de codigo evaluada en LiveCodeBench y en una suite local de 20 problemas lo hace util para revision de diffs, generacion de tests y refactorizacion sin depender de APIs externas.
- Razonamiento matematico y resolucion de problemas: con un 90 % declarado en AIME 2024 (9/10) puede emplearse para tutorizacion tecnica, comprobacion de derivaciones y generacion de problemas similares en entornos de investigacion.
- Procesamiento de documentos con imagen y texto: al conservar el proyector de vision mmproj en F16, puede extraer informacion de capturas, diagramas y paginas escaneadas junto con texto para clasificacion o resumen.
- Despliegue en un cluster de GPU Pascal sin driver moderno de Tensor Cores: el modelo se presenta como compatible con driver 580 LTS y CUDA 12.6 a 12.9 (por debajo de 13.0), lo que permite reutilizar flotas antiguas para tareas de razonamiento y codigo.
- Aceleracion de la generacion con drafter DFlash2: el sidecar de decodificacion especulativa K=7 permite reducir la latencia por token en generacion autoregresiva, segun se declara en el dossier de ingenieria del autor.
- Investigacion sobre cuantizacion y rendimiento en arquitecturas legacy: al estar documentados los tiers de optimizacion (Tier-1 a Tier-4), sirve como caso de estudio reproducible para medir el impacto de la requantizacion lineal frente a formatos con I-Matrix.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index del repositorio; no estan verificados por un tercero.

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| LiveCodeBench v5_v6 (N=30 estratificado) | Pass@1 | 73,3 % | 22/30; no verificado |
| LiveCodeBench v5_v6 (N=30 estratificado) | Final Verified Pass | 90 % | 27/30: 10/10 Easy, 10/10 Med, 7/10 Hard; no verificado |
| AIME 2024 (N=10) | Accuracy | 90 % | 9/10; no verificado |
| coding_eval_v1 (N=20, T=0,6) | Pass Rate | 75 % | 15/20; los 20/20 son resolubles en varias semillas; no verificado |

No se han publicado otros resultados de benchmarks en la informacion disponible. El autor declara, ademas, un rendimiento de 160-209 tokens/s en Pure Q8_0 con el motor sFNX sobre GP102, extremo no acompanado de metodologia de medicion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 61,4 GB y los dos shards principales suman 55,90 GiB en Q8_0, por lo que la inferencia requiere en torno a 56-60 GiB de VRAM util para cargar los pesos en memoria.
- GPU recomendadas por el autor: GP102 sm_61, es decir, Quadro P6000, Tesla P40, GTX 1080 Ti y Titan Xp; la tier documentada cubre 11-48 GB por GPU y asume despliegue multi-GPU.
- Cabe en consumer GPU: no cabe una sola GTX 1080 Ti (11 GB); se necesita agregar varias GPU Pascal, una configuracion tipo multi-GPU GP102.
- Opciones de despliegue: el autor proporciona un motor multi-GPU sFNX derivado de johnfink8/sfnx para GP102; al tratarse de GGUF v3 tambien seria en principio cargable en llama.cpp o en Ollama siempre que el backend soporte sm_61 y los cuantizados Q8_0; el drafter DFlash2 se carga como sidecar de decodificacion especulativa.
- Latencia y throughput: el autor declara 160-209 tokens/s en Pure Q8_0 sobre GP102 con sFNX; no se documenta la latencia ni la metodologia exacta para obtener esa cifra.
- Restricciones de software: driver 580 LTS (o nvdriver P2P) y CUDA 12.6 a 12.9, siempre inferior a 13.0; cualquier backend que introduzca tensores BF16/FP16 o IQ* puede romper la carga o penalizar el rendimiento en sm_61.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF (este) | 35B totales / ~3B activos (no verificado) | 81.920 | LiveCodeBench Pass@1 73,3 %, AIME 2024 90 % | Apache 2.0 | GGUF Q8_0 para sm_61; HF 4178 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | no disponible en la informacion | Apache 2.0 | Pesos originales en HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter de decodificacion especulativa | no disponible | no disponible en la informacion | Apache 2.0 | HF; usado como sidecar Q8_0 en esta release |
| Modelos densos de ~32-35B en GGUF Q8_0 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos enlazados por el autor; no se dispone en la informacion proporcionada de resultados comparables para terceros en la misma categoria.

## Limitaciones y advertencias

- Recuento de parametros no verificado: el autor advierte que el recuento declarado no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Sesgos conocidos: no disponible; la etiqueta Uncensored sugiere una salida menos filtrada, pero no se documenta el alcance del ajuste.
- Riesgo de alucinacion: inherente a modelos generativos; los benchmarks declarados no verificados no eliminan este riesgo en produccion.
- Idioma: la información de idiomas soportados no esta disponible, por lo que no se garantiza calidad en castellano.
- Restriccion de plataforma: el cuantizado esta optimizado para sm_61; sobre arquitecturas modernas con Tensor Cores el rendimiento puede ser inferior a otras cuantizaciones Q8_0 no restringidas.
- Dependencia de versiones: requiere driver 580 LTS y CUDA 12.6-12.9 (<13.0); fuera de ese rango puede fallar la carga.
- Requisitos de hardware: Q8_0 de 35B exig­e alrededor de 56-60 GiB de VRAM total; no es viable en una unica GPU de consumo.
- Decodificacion especulativa: el sidecar DFlash2 K=7 asume coherencia con el drafter; discrepancias de version pueden degradar la calidad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la atribucion a Qwen/Qwen4-35B-A3B, RadixArk/Qwen4-35B-A3B-Dflash2 y johnfink8/sfnx.
- Marco de despliegue: el motor sFNX derivado es una pieza externa a mantener por el autor; no se documentan garantias de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor multi-GPU sFNX: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Dossier de benchmarks: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race/blob/main/docs/QWEN4_35B_SFNX_DFLASH2_Z420_DOSSIER.md
- Guia de arquitectura sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Coleccion Tier: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Pipeline FP64 (guia): https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
