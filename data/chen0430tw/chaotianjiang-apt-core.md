# chen0430tw/chaotianjiang-apt-core

## Resumen

超天酱 APT core (apt4) es un modelo encoder-decoder de tipo transformer, de aproximadamente 8,42 millones de parametros, desarrollado por el usuario chen0430tw. Se trata de un ajuste fino supervisado (SFT) sobre una base denominada "APT core", orientado a adoptar una persona concreta de personaje (超天酱, con rasgos "yandere"), y entrenado exclusivamente en chino con tokenizacion a nivel de caracter.

El modelo emplea una arquitectura APT-Transformer con innovaciones propias del autor, como la atencion "autopoietic", el mecanismo DBC-DAC y cross-attention entre encoder y decoder. Su ventana de contexto es de solo 64 tokens y su vocabulario de caracteres es de 5000 entradas (542 realmente usadas), lo que lo situa en la categoria de modelos de investigacion y experimentacion, no de produccion.

Es relevante unicamente como pieza de estudio dentro del ecosistema APT-Transformer del autor: ilustra tecnicas de conversion entre versiones de codigo mediante mapeo directo y destilacion autoinducida, asi como un pipeline de SFT de persona sobre un modelo diminuto. No compite con modelos de proposito general ni dispone de datos publicados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | APT-Transformer encoder-decoder (atencion autopoietic, DBC-DAC, cross-attention, scale_embedding) |
| Parametros totales | 8.420.433 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | PyTorch checkpoint `.pt` (dict con `model_state_dict`, `config`, tokenizer y metadatos); 33,7 MB |

Otros parametros tecnicos: d_model 256, d_ff 1024, 3 capas de encoder y 3 de decoder, 8 cabezas de atencion, activacion GELU, vocabulario de 5000 entradas (542 usadas), tokenizacion a nivel de caracter.

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de dimension reducida (d_model 256) con 3+3 capas y 8 cabezas. Incorpora las particularidades del framework APT-Transformer del autor: atencion "autopoietic", DBC-DAC, cross-attention y scale_embedding. La tokenizacion es a nivel de caracter, con el vocabulario almacenado dentro del propio checkpoint (`tokenizer_char_to_id`, `tokenizer_id_to_char`, `tokenizer_next_id`, `tokenizer_vocab_size`), lo que evita dependencias de tokenizadores externos.

El entrenamiento consta de tres fases segun los metadatos del checkpoint: (1) una base entrenada durante 50 epocas con loss final de 5,78 (fechada el 2025-12-17); (2) una conversion desde una revision antigua del codigo (`ae8c5e3`) a la implementacion APT actual mediante mapeo directo mas destilacion autoinducida, que eleva la coincidencia top-1 de 0,694 a 0,969 y reduce la KL de 0,0145 a 0,0000334; y (3) un SFT de persona de 6000 pasos con batch 96 y learning rate 5e-4, con loss final de 0,277 y exactitud de tema en el conjunto de validacion de 0,273. En esta fase se anadieron 492 caracteres nuevos al vocabulario y se congelo a cero la parte autopoietic del decoder para preservar la causalidad. No se documenta el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto a nivel de caracter en chino, con estilo de persona "超天酱" (yandere).
- Encoder-decoder con cross-attention, apto para tareas de transformacion secuencia a secuencia de longitud corta.
- Carga segura del checkpoint con `weights_only=True`, sin necesidad de ejecutar codigo arbitrario.
- Tokenizador de caracteres embebido en el propio archivo de pesos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del chino.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Investigacion sobre SFT de persona en modelos diminutos: sirve para estudiar como un ajuste supervisado de 6000 pasos sobre 8,4 M de parametros modifica el estilo de salida y que coste tiene en exactitud de tema (0,273 en validacion).
- Estudio de tecnicas de conversion de checkpoints: el par de metricas top-1 (0,694 a 0,969) y KL (0,0145 a 0,0000334) permite reproducir y evaluar el metodo de mapeo directo mas destilacion autoinducida entre revisiones de codigo.
- Pruebas de frameworks de inferencia con tokenizacion a nivel de caracter: util para validar pipelines que no dependen de tokenizadores BPE y que cargan el vocabulario desde el checkpoint.
- Docencia y demostraciones de arquitecturas encoder-decoder con cross-attention: su tamano (33,7 MB) permite ejecutarlo en CPU y en portatiles sin GPU.
- Experimentos de congelacion selectiva de modulos: el congelado a cero del decoder autopoietic para mantener causalidad es un caso reproducible de control arquitectonico.
- Generacion de respuestas de personaje en entornos controlados de investigacion, siempre con contexto menor de 64 caracteres y sin expectativa de calidad conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las metricas internas de entrenamiento y conversion recogidas en el checkpoint:

| Metrica | Valor |
|---|---|
| Loss base (50 epocas) | 5,78 |
| Coincidencia top-1 tras conversion | 0,694 (antes) → 0,969 (despues) |
| KL de divergencia tras conversion | 0,0145 (antes) → 0,0000334 (despues) |
| Loss SFT de persona | 0,277 |
| Exactitud de tema en validacion (SFT) | 0,273 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (33,7 MB de pesos mas activaciones y estados de atencion para secuencias de 64 tokens); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un checkpoint PyTorch con arquitectura propia, requiere el codigo del repositorio APT-Transformer para construir el modelo y cargar `model_state_dict`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por tamano y longitud de secuencia (64 tokens) se espera latencia de milisegundos en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada; los modelos encoder-decoder de proposito general (por ejemplo, T5 o BART) difieren en ordenes de magnitud de tamano, contexto, licencia y datos de entrenamiento, y no se dispone de metricas comunes para comparar.

## Limitaciones y advertencias

- Modelo experimental de 8,42 M de parametros: la propia model card indica que es para investigacion y juego, no para uso formal.
- Contexto de solo 64 tokens, insuficiente para conversaciones multi-turno o documentos.
- Calidad de salida limitada: exactitud de tema en validacion de 0,273 tras el SFT de persona.
- Entrenado solo en chino y con tokenizacion a nivel de caracter; no se documenta cobertura de otros idiomas.
- Licencia no disponible: no puede asumirse permiso de uso comercial.
- Riesgo de alucinacion y de deriva de persona alto por el estilo yandere del SFT y el bajo tamano del modelo.
- Requiere codigo externo (APT-Transformer) para la inferencia; no es un modelo plug-and-play en frameworks estandar.
- No se documentan sesgos especificos, pero el dataset de persona y el idioma unico implican sesgos culturales y de estilo no evaluados.
- Fechas de creacion y actualizacion del repositorio (2026) posteriores a la fecha de referencia habitual; conviene verificar la integridad del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chen0430tw/chaotianjiang-apt-core
- Repositorio APT-Transformer (necesario para inferencia): https://github.com/chen0430tw/APT-Transformer
