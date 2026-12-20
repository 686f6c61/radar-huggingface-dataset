# Eikovo/minty-1.0-600M

## Resumen

mintSheets (StaffMint-L) es un modelo de generacion de partituras simbolicas en notacion ABC, desarrollado por Eikovo como ajuste fino de NotaGen-X (ElectricAlexis/NotaGen). Resuelve un problema muy especifico: generar composiciones clasicas multi-instrumento coherentes en formato simbolico convertible a MusicXML, PDF y MIDI. Esta orientado a musica clasica orquestal, de camara, para teclado, coral y lied.

El modelo parte de los 20 capas y 1024 tokens de contexto de NotaGen-X y los amplia a 24 capas y 2048 tokens mediante insercion de identidad al estilo LLaMA-Pro, seguida de ajuste fino completo con una tasa de aprendizaje base de 5e-6. El resultado son 595,8 millones de parametros unicos en precision FP16 (1,14 GB), con un decodificador por parches (patch-level) y otro a nivel de caracter.

Su relevancia actual es acotada pero clara: es un checkpoint pequeno, con licencia MIT, entrenado sobre corpus de dominio publico y con licencias abiertas (PDMX, CPDL, OpenScore, NIFC), lo que facilita su uso en investigacion de generacion musical simbolica y en herramientas de composicion asistida sin depender de modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NotaGenLMHeadModel (decodificador GPT-2 a nivel de parche y de caracter) |
| Parametros totales | 595.759.360 (~595,8 M unicos; 595.923.200 elementos en el state dict incluyendo lm_head atado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens a nivel de parche; 17 a nivel de caracter |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP16) |
| Idiomas soportados | no disponible (salida en notacion ABC, no texto natural) |
| Licencia | MIT (preserva el aviso MIT de NotaGen) |
| Formato de pesos | PyTorch `.pth` (`best_model_fp16.pth`, torch.float16, 1.191.971.013 bytes) |

Detalles adicionales verificados del checkpoint: decodificador de parches de 24 capas con `wpe = (2048, 1280)` y 477.506.560 parametros; decodificador de caracteres de 6 capas con `wpe = (17, 1280)` y 118.416.640 tensores con `lm_head` y `wte` atados; tamano oculto 1280 y 20 cabezas de atencion. Formato de prompt: `%<Periodo>\n%<Compositor>\n%<Instrumentacion>\n`.

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 de dos niveles: un decodificador de parches que procesa secuencias de 2048 posiciones con 24 capas y un decodificador de caracteres de 6 capas que genera el texto ABC posicion a posicion. El crecimiento desde NotaGen-X se hizo con insercion de identidad inicializada al estilo LLaMA-Pro, anadiendo 4 capas al decodificador de parches y duplicando la ventana de contexto de 1024 a 2048, con un incremento de +80,0 M de parametros.

El ajuste fino se realizo sobre 5.830 partituras unicas deduplicadas por titulo normalizado (5.478 de entrenamiento y 352 de evaluacion), con 6 epocas, 2.058 pasos de optimizador y tamano de lote efectivo de 16 (micro-lote 1, acumulacion de gradiente 16), checkpointing de gradiente activado, sin saltos por OOM ni por NaN. La aumentacion consistio en transposicion de ±2 semitonos solo en las categorias Keyboard y Choral; los conjuntos de camara y las obras vocal-orquestales se mantuvieron sin transponer para respetar los rangos idiomaticos de los instrumentos. Las metricas finales de la epoca 6 fueron perdida de entrenamiento 0,2512, perdida de evaluacion 0,2544 (brecha de 0,0032) y perplejidad de evaluacion 1,29. Los datos provienen de PDMX Classical (CC0/dominio publico), CPDL (dominio publico), NIFC (CC-BY-4.0), OpenEWLD (MIT), Jukebox (PDM 1.0), corpus ABC de Dahlhoff/Dreysser/Arendsee (dominio publico), OpenScore/Lieder y OpenScore/StringQuartets (CC0-1.0) y josquin-research-project/jrp-scores. Se filtraron los compositores presentes en el modelo base, conservando parientes distintos como C.P.E. Bach, J.C. Bach, A. Scarlatti y F. Berwald.

## Capacidades

- Generacion de partituras simbolicas en notacion ABC condicionada por periodo, compositor e instrumentacion.
- Cobertura de seis categorias de instrumentacion: Orchestral, Chamber, Keyboard, Choral, Art Song y Vocal-Orchestral.
- Generacion multi-instrumento con coherencia entre partes, gracias al contexto ampliado de 2048 tokens a nivel de parche.
- Salida convertible a MusicXML, PDF y MIDI mediante MuseScore o `abctoolkit`.
- Condicionamiento por compositor y periodo mediante el formato de prompt de tres lineas.
- No dispone de tool calling, function calling, modo agente ni capacidades de vision o audio.
- No es un modelo conversacional: no procesa ni genera lenguaje natural.

## Casos de uso

- Generacion asistida de borradores orquestales: dado un periodo y una instrumentacion, el modelo produce una partitura ABC completa que el compositor puede revisar y editar en MuseScore, aprovechando la ventana de 2048 tokens para obras de mayor duracion que en el modelo base.
- Investigacion en generacion musical simbolica: sirve como linea base reproducible con licencia MIT y pesos FP16 de 1,14 GB, adecuada para experimentos academicos sobre modelado de estructura musical y condicionamiento por compositor.
- Creacion de material didactico de armonia y contrapunto: se pueden generar ejercicios corales o para teclado en estilos historicos concretos para usar en clases de analisis musical.
- Prototipado de herramientas de composicion para DAW: la salida ABC puede convertirse a MIDI y cargarse en un secuenciador para explorar ideas rapidamente en un flujo de trabajo de produccion.
- Generacion de repertorio de dominio publico para bibliotecas musicales digitales: al entrenarse con corpus abiertos y filtrar compositores del modelo base, permite ampliar catalogos con piezas nuevas en estilos clasicos sin problemas de derechos sobre las fuentes.
- Benchmarking de modelos musicales: el checkpoint ofrece metricas de perdida y perplejidad declaradas por el autor (0,2544 y 1,2897) que pueden servir como referencia en comparativas de generacion simbolica.

## Benchmarks y rendimiento

| Conjunto | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| mintSheets (StaffMint-L, 24L @ 2048 ctx) | Generacion de partituras simbolicas (notacion ABC) | Eval Cross-Entropy Loss | 0,2544 | No |
| mintSheets (StaffMint-L, 24L @ 2048 ctx) | Generacion de partituras simbolicas (notacion ABC) | Eval Perplexity | 1,2897 | No |

Datos declarados por el autor en el model-index de la model card. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,2 GB para los pesos, mas el estado de la cache KV para 2048 posiciones y el overhead del framework; en la practica cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores; tambien funciona en A100, H100 o L4 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU con latencia mayor.
- Opciones de despliegue: el modelo se carga con PyTorch y `transformers` importando `NotaGenLMHeadModel` desde `finetune/utils.py` de ElectricAlexis/NotaGen; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mintSheets (StaffMint-L) | 595,8 M | 2048 (parche) | MIT | Hugging Face (Eikovo/mintSheets) | 24 capas, ajuste fino sobre NotaGen-X con corpus abiertos |
| NotaGen-X (ElectricAlexis/NotaGen) | 515,7 M | 1024 (parche) | MIT | Hugging Face (ElectricAlexis/NotaGen) | Modelo base, 20 capas |
| Otros modelos de generacion musical simbolica | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion musical: el modelo puede generar progresiones armonicas o instrumentaciones incoherentes en pasajes largos, especialmente cerca del limite de 2048 tokens.
- Sesgos de dominio: el entrenamiento se centra en musica clasica europea de dominio publico y licencias abiertas, por lo que el estilo queda restringido a ese repertorio y epoca.
- Limitacion de idiomas: no es un modelo de texto natural; no debe esperarse soporte multilingue ni conversacional.
- Restricciones de licencia: el modelo es MIT, pero parte del corpus de ajuste fino (NIFC) es CC-BY-4.0 y requiere atribucion; el autor recomienda verificar el cumplimiento legal y comercial para cada caso de uso concreto, incluyendo la ascendencia de preentrenamiento.
- Caveat de produccion: el checkpoint esta en FP16 sin cuantizaciones publicadas; el formato de carga requiere importar codigo de NotaGen (`finetune/utils.py`), lo que anade una dependencia externa al pipeline.
- Verificacion: las metricas de benchmark estan declaradas por el autor y marcadas como no verificadas.
- Repositorio: 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Eikovo/minty-1.0-600M
- Modelo base NotaGen: https://huggingface.co/ElectricAlexis/NotaGen
- Corpus PDMX: https://huggingface.co/datasets/cstr/cometbeat-assets
- OpenScore/Lieder: https://github.com/OpenScore/Lieder
- OpenScore/StringQuartets: https://github.com/OpenScore/StringQuartets
- josquin-research-project/jrp-scores: https://github.com/josquin-research-project/jrp-scores
- NIFC Polish Music in Open Access: no disponible (enlace directo no incluido en la informacion proporcionada)
