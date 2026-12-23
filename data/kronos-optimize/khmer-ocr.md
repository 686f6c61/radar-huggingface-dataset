# kronos-optimize/khmer-ocr

## Resumen

`kronos-optimize/khmer-ocr` es una coleccion empaquetada de cuatro reconocedores de lineas de texto jemer (khmer), orientados tanto a escritura manuscrita como impresa, extraidos del proyecto Khmer-Handwriting-OCR. No es un modelo unico ni un pipeline OCR de pagina completa: agrupa cuatro arquitecturas distintas de reconocimiento de lineas (Chakkhu, CNN_Attention_Decoder, CNN_Transformer_CTC y CRNN_CTC) con sus checkpoints, codigos y vocabularios respectivos, cada uno en su propio subdirectorio.

El paquete esta pensado para investigacion, evaluacion y prototipado de OCR en jemer y texto mixto jemer/latin. Cada variante emplea una combinacion diferente de codificador convolucional y decodificador (Transformer con CTC, atencion GRU, CTC puro o BiLSTM con CTC), lo que permite comparar enfoques sobre el mismo problema. El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache-2.0, aunque el propio autor advierte de que la licencia del paquete no garantiza los derechos de redistribucion de todos los componentes upstream.

Su relevancia radica en cubrir un idioma de bajos recursos como el jemer con varias alternativas de arquitectura listas para evaluar, si bien requiere cargar el codigo PyTorch especifico del proyecto y no es compatible con `transformers.AutoModel` de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro variantes: CNN + Transformer encoder con cabeza CTC y decodificador por clusters (Chakkhu); ResNet34/BiGRU con decodificador GRU de atencion (CNN_Attention_Decoder); ResNet18 multiescala + Transformer + CTC (CNN_Transformer_CTC); CNN + BiLSTM + CTC (CRNN_CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no disponible (son reconocedores de linea, no modelos de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | km (jemer), en (latin, en texto mixto) |
| Licencia | Apache-2.0 (con advertencias sobre componentes upstream) |
| Formato de pesos | safetensors y checkpoints PyTorch (.pt, .pth) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro aproximaciones de reconocimiento de lineas. Chakkhu combina un codificador CNN con un encoder Transformer, una cabeza CTC y un decodificador por clusters. CNN_Attention_Decoder usa un codificador ResNet34 con BiGRU y un decodificador GRU con atencion. CNN_Transformer_CTC emplea un CNN ResNet18 multiescala seguido de encoder Transformer y CTC. CRNN_CTC es la variante clasica de CNN con LSTM bidireccional y CTC. Todas operan sobre imagenes de linea recortadas, no sobre paginas completas.

No se dispone de datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a OCR). El autor indica que las metricas y los datos de entrenamiento varian segun el enfoque y remite a los README de cada subdirectorio. Cada modelo requiere su propio codigo, configuracion, vocabulario y preprocesado (incluida la altura de imagen), y no existe un unico `config.json` ni un cargador comun.

## Capacidades

- Reconocimiento de texto jemer manuscrito e impreso a nivel de linea.
- Reconocimiento de texto mixto jemer/latin.
- Cuatro arquitecturas alternativas para comparar precision y coste computacional.
- Checkpoints en safetensors y PyTorch (.pt/.pth) segun la variante.
- No incluye deteccion de lineas ni segmentacion de pagina: requiere recorte previo de la linea.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Digitalizacion de manuscritos jemer: tras recortar lineas con procesamiento clasico de imagen, cada reconocedor transcribe la linea a texto, util para archivos historicos o documentos administrativos.
- Prototipado de pipelines OCR para idiomas de bajos recursos: permite evaluar y comparar las cuatro arquitecturas sobre un mismo conjunto de lineas jemer antes de elegir una para produccion.
- Extraccion de texto de formularios y documentos impresos en jemer: combinando un detector de lineas externo con uno de estos reconocedores se obtiene texto estructurado por linea.
- Investigacion academica en reconocimiento de escritura: las variantes CTC, atencion y Transformer facilitan estudios comparativos de decodificacion y arquitectura.
- Transcripcion de texto mixto jemer/latin: adecuado para documentos que mezclan caracteres jemer con numeros o palabras en latin.
- Evaluacion de calidad de imagen y preprocesado: al depender fuertemente del recorte y la calidad, sirve para medir el impacto de distintas tecnicas de mejora de imagen en la precision final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo ocupa 0,4 GB, por lo que cada checkpoint individual es pequeno y cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponible; por el tamano de los checkpoints, cualquier GPU con unos pocos GB de VRAM deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del paquete, aunque no se especifica el modelo concreto.
- Opciones de despliegue: carga mediante codigo PyTorch especifico del proyecto; no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). Descarga con `snapshot_download` de `huggingface_hub`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kronos-optimize/khmer-ocr | Coleccion de 4 reconocedores de linea | km, en | no aplica | Apache-2.0 (con caveats) | Hugging Face |
| Alternativas de OCR jemer | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos similares.

## Limitaciones y advertencias

- Los resultados dependen fuertemente del recorte de linea, la calidad de imagen y el estilo o escritura objetivo.
- Las metricas y los datos de entrenamiento varian entre las cuatro variantes, por lo que no son directamente comparables sin evaluacion propia.
- No es un sistema de layout de pagina ni de segmentacion de caracteres de extremo a extremo.
- Requiere codigo, configuracion y vocabulario especificos por subdirectorio, y versiones compatibles de PyTorch y Python; no funciona como `transformers.AutoModel`.
- La licencia Apache-2.0 del paquete no garantiza por si sola los derechos de redistribucion de datasets, inicializaciones preentrenadas, codigo o checkpoints upstream; antes de uso comercial o redistribucion hay que verificar la procedencia y las licencias de cada componente.
- Riesgo de alucinacion en OCR: posible confusion de caracteres jemer similares o de texto mixto, especialmente con imagenes de baja calidad.
- No hay datos publicados de sesgos ni de rendimiento por dominio.

## Enlaces

- Hugging Face: https://huggingface.co/kronos-optimize/khmer-ocr
- Proyecto fuente: kronos-optimize/Khmer-Handwriting-OCR (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Subdirectorios del repositorio: `Chakkhu/`, `CNN_Attention_Decoder/`, `CNN_Transformer_CTC/`, `CRNN_CTC/` (cada uno con su propio README)
