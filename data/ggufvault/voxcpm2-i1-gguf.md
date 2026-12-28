# ggufvault/VoxCPM2-i1-GGUF

## Resumen

VoxCPM2-i1-GGUF es la version cuantizada en formato GGUF del modelo VoxCPM2 de openmb, publicada por ggufvault. Se trata de una conversion con cuantizaciones no lineales de tipo IQ, generadas con llama.cpp e iMatrix como corpus de calibracion, pensadas para ejecutar el modelo en local mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI. El repositorio incluye tres variantes: IQ4_NL, IQ4_XS e IQ3_M.

Aunque la model card etiqueta el pipeline como text-generation, las etiquetas y la descripcion del modelo lo identifican como un sistema de texto a voz (TTS) con clonacion de voz, diseno de voz y arquitectura de difusion, lo que supone una discrepancia relevante respecto a la metainformacion del Hub. El modelo base es openbmb/VoxCPM2 y la licencia es Apache 2.0.

Es relevante ahora porque permite desplegar un TTS multilingue de aproximadamente 1,47B de parametros (metadatos del Hub; la model card indica 2,29B) en menos de 1 GB de disco con las cuantizaciones IQ, algo viable en equipos de consumo. No obstante, la ficha debe leerse con cautela: no se aportan resultados de benchmarks y el soporte real de las operaciones de audio en tiempo de ejecucion de llama.cpp no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; la model card cita difusion y etiquetas de audio/text-to-speech para el modelo base |
| Parametros totales | 1.471.744.128 segun metadatos del Hub (la model card indica 2,29B; discrepancia no resuelta) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible oficialmente; los ejemplos de ejecucion usan -c 8192 y num_ctx 8192 |
| Tipos de cuantizacion | IQ4_NL (0,91 GB), IQ4_XS (0,87 GB), IQ3_M (0,75 GB); metodo iMatrix con proteccion de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat ChatML embebida |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe en detalle la arquitectura interna del modelo base. Las etiquetas indican difusion y audio, y el pipeline declarado en el Hub es text-generation, por lo que la informacion disponible es contradictoria y no permite afirmar si el modelo opera como un transformer autoregresivo estandar o como un sistema de difusion para sintesis de voz.

Sobre el proceso de cuantizacion si hay datos concretos: las cuantizaciones IQ se generaron con llama.cpp a partir de openbmb/VoxCPM2 usando un corpus de calibracion denominado bartowski_v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion empleo 40 fragmentos de 512 tokens (aproximadamente 20.480 tokens) con perfil de proteccion de tensores sota_protect. No se documenta el entrenamiento original del modelo base: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) segun las etiquetas del repositorio.
- Clonacion de voz y diseno de voz, segun las etiquetas voice-cloning y voice-design.
- Soporte multilingue declarado en ocho idiomas: chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances.
- Plantilla de chat ChatML embebida en el GGUF, compatible con --jinja en llama.cpp.
- Compatibilidad declarada con endpoints (tag endpoints_compatible) y con Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Sintesis de voz local en escritorio: cargar VoxCPM2.i1-IQ4_XS.gguf con llama.cpp o LM Studio permite generar voz en equipos sin GPU dedicada, con un peso de 0,87 GB y unos 1,5 GB de memoria.
- Asistentes conversacionales autoalojados: la plantilla ChatML y los tokens de parada <|im_end|> y <|im_start|> permiten integrar el modelo en Ollama o Open WebUI como backend de un asistente sin depender de servicios en la nube.
- Generacion de voz multilingue: el modelo declara soporte para ocho idiomas, lo que lo hace adecuado para contenidos en chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances desde una unica instalacion.
- Clonacion y diseno de voz para prototipado: las etiquetas voice-cloning y voice-design sugieren su uso en pruebas de doblaje o generacion de voces sinteticas en fase de desarrollo; requiere validacion previa en el entorno de ejecucion elegido.
- Despliegue en contenedores o entornos restringidos: el tamano de 0,75-0,91 GB por archivo facilita incluir el modelo en imagenes Docker o dispositivos con almacenamiento limitado mediante Ollama con un Modelfile.
- Integracion en pipelines de servidor: llama-server expone una API compatible con OpenAI en el puerto indicado, lo que permite conectarlo a aplicaciones existentes sin reescribir la capa de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica comparaciones cualitativas entre cuantizaciones (IQ4_NL supera a Q4_K_S con tamano similar; IQ3_M supera a Q3_K_M), sin cifras medidas.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,5 GB para IQ4_NL e IQ4_XS, y 1,4 GB para IQ3_M, segun la model card.
- GPU recomendadas: no hay recomendaciones especificas publicadas; por tamano, el modelo cabe en GPU de consumo con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), asi como en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: si, con las tres cuantizaciones disponibles.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. Los ejemplos de la model card usan -ngl 99 y -fa auto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxCPM2-i1-GGUF (este repositorio) | 1,47B (metadatos) / 2,29B (model card) | No disponible | Apache 2.0 | GGUF, 0,75-0,91 GB |
| VoxCPM2-GGUF (ggufvault, cuantizaciones K estandar) | Mismo modelo base | No disponible | Apache 2.0 | GGUF, Q8_0 a Q4_K_M |
| openbmb/VoxCPM2 (modelo base) | 1,47B-2,29B | No disponible | Apache 2.0 | Pesos originales en transformers |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de TTS de la misma categoria.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 1.471.744.128 parametros, mientras que la model card afirma 2,29B. Conviene verificar el archivo real antes de dimensionar infraestructura.
- Incoherencia de pipeline: el Hub declara text-generation, pero las etiquetas y la descripcion apuntan a texto a voz con difusion. La CUANTIZACION en GGUF de un modelo de difusion de audio puede no ser funcional en llama.cpp; no se documenta ninguna prueba de generacion de audio.
- Riesgo de alucinacion: no hay evaluaciones publicadas de calidad, ni de fidelidad voz-texto ni de artefactos en la sintesis.
- Idiomas: aunque se declaran ocho, no hay datos de cobertura, calidad por idioma ni evaluaciones objetivas.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse si los datos de entrenamiento del modelo base imponen condiciones adicionales no reflejadas en la model card original.
- Calibracion de cuantizacion: el corpus de calibracion son datos de chat, matematicas y codigo, no audio; las cuantizaciones IQ podrian degradar mas de lo habitual las capas especificas de audio si estas existieran.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Cuantizaciones K estandar: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (en Hugging Face)
