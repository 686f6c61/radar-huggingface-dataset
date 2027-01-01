# namasugi/Anima-Turbo-v1.2b-CoreML-SnapRef

## Resumen

Anima Turbo v1.2b CoreML SnapRef es una conversion a formato Core ML del modelo de generacion de imagenes anime Anima (v1.2b), desarrollado por circlestone-labs y convertido por el usuario namasugi para su ejecucion en Apple Silicon (Mac e iPhone). El paquete integra los tokenizadores Qwen3 y T5, un codificador de texto cuantizado, cuatro bloques DiT cuantizados, una tabla de modulacion precalculada y el codificador/decodificador VAE, ademas del adaptador SnapRef v3 para condicionamiento por imagen de referencia.

La relevancia de esta version radica en que permite inferencia local de text-to-image en dispositivos Apple sin depender de la nube: emplea decodificacion Euler con CFG 1, cubre de 4 a 12 pasos (8 por defecto), soporta prompts de hasta 512 tokens y seis resoluciones de imagen (512x512, 768x1024, 1024x768, 832x1216, 1216x832 y 1024x1024) con los mismos pesos.

Al estar distribuida bajo la CircleStone Labs Non-Commercial License, la licencia restringe el uso a fines no comerciales, lo que limita su adopcion en productos comerciales sin acuerdo adicional con CircleStone Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion text-to-image con DiT (Diffusion Transformer) y adaptador SnapRef v3; conversión Core ML |
| Parametros totales | no disponible (repo de 7,8 GB; Anima v1.2b) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens de prompt (funciones dynamicas con buckets 64, 128, 256 y 512) |
| Tipos de cuantizacion | Pesos cuantizados (text encoder cuantizado, cuatro chunks DiT cuantizados); contextos en FP16 |
| Idiomas soportados | Ingles y japones (segun tags y model card) |
| Licencia | CircleStone Labs Non-Commercial License (derivada); componentes Apache-2.0 y NVIDIA Open Model License |
| Formato de pesos | Core ML `.mlmodelc` compilados |

## Arquitectura y entrenamiento

El modelo es una conversion a Core ML del modelo base Anima v1.2b, que a su vez es un modelo derivado de NVIDIA Cosmos-Predict2-2B-Text2Image. La arquitectura de generacion es un Diffusion Transformer (DiT) dividido en cuatro chunks para su ejecucion en Neural Engine, acompanado de un codificador de texto Qwen3-0.6B cuantizado (con tokenizadores Qwen3 y T5), un VAE Qwen-Image y una tabla de modulacion precalculada. La inferencia utiliza muestreo Euler con CFG 1 y entre 4 y 12 pasos (8 por defecto), lo que reduce el coste computacional frente a metodos de difusion clasicos.

La conversion incorpora optimizaciones especificas de Apple Silicon: funciones de codificador de texto con anchos de secuencia (seq64, seq128, seq256, seq512) y cadenas de funciones para Neural Engine en las entradas largas, funciones DiT por resolucion de salida y variantes con contexto 64/128/256/512 para seleccion dinamica. El adaptador SnapRef v3 anade condicionamiento por imagen de referencia mediante una pasada independiente que usa las primeras 64 posiciones por canal del prompt vacio. No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de imagenes anime a partir de prompts de texto (text-to-image) en seis resoluciones soportadas.
- Condicionamiento por imagen de referencia mediante SnapRef v3 (target pass y ref pass separados).
- Soporte de prompts multilingues: ingles y japones.
- Muestreo acelerado con Euler y CFG 1 en regimen Turbo (4-12 pasos, 8 por defecto).
- Ejecucion en Apple Silicon con aceleracion por Neural Engine y CPU; especializacion de funciones por dispositivo.
- Seleccion dinamica de contexto de codificador de texto y de DiT (buckets 64, 128, 256 y 512).
- No dispone de tool calling, function calling, modo de razonamiento explicito, ni capacidades de audio o vision mas alla del condicionamiento por referencia.

## Casos de uso

- Ilustracion local en Mac con Apple Silicon: generar imagenes anime a partir de prompts de hasta 512 tokens sin conexion, aprovechando los cuatro chunks DiT cuantizados y las funciones especificas por resolucion.
- App movil de generacion de imagenes en iPhone: la model card indica que la app usa contexto fijo 512 y funciona en los seis tamanos; es adecuada para apps creativas que operan offline en el dispositivo.
- Generacion condicionada por estilo o personaje: usar SnapRef v3 con una imagen de referencia (target y ref pass) para mantener consistencia visual entre generaciones.
- Prototipado de pipelines text-to-image para investigacion no comercial: validar prompts y parametros de muestreo (pasos, resolucion) antes de portar el flujo a otro backend.
- Creacion de activos artisticos para proyectos personales o academicos: dado que la licencia no permite uso comercial, encaja en entornos educativos o de aficionados.
- Evaluacion de rendimiento Core ML: probar cadenas de funciones en Neural Engine (seq256 y seq512) y comparar rutas CPU frente a CPU+Neural Engine en Mac con chip serie M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo Apple Silicon (Mac con chip M o iPhone reciente); la conversion esta pensada para Core ML y Neural Engine.
- VRAM/RAM unificada estimada: el repositorio ocupa 7,8 GB; el modelo cargado en ejecucion requiere memoria unificada acorde al tamano de los cuatro chunks DiT, codificador de texto y VAE (cifra exacta no disponible).
- La model card confirma pruebas de las cadenas 256 y 512 en un Apple M5 con CPU y Neural Engine activados; no garantiza rendimiento en iPhone.
- No se indican GPU NVIDIA compatibles ni existe soporte para CUDA en este paquete.
- Despliegue exclusivamente mediante Core ML (`.mlmodelc`) y `MLModelConfiguration`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; se advierte que el primer uso de cada funcion puede tardar considerablemente por la especializacion en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto prompt | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima Turbo v1.2b CoreML SnapRef | no disponible (7,8 GB repo) | 512 tokens | Core ML | Non-Commercial (CircleStone) | Hugging Face |
| Anima v1.2b (base) | no disponible | no disponible | safetensors (previsible, no confirmado) | CircleStone Labs Non-Commercial License | Hugging Face |
| NVIDIA Cosmos-Predict2-2B-Text2Image | aprox. 2B (por nombre) | no disponible | no disponible | NVIDIA Open Model License | no disponible |
| SnapRef v3 adaptador | no disponible | 64 posiciones por canal en ref pass | no disponible | CircleStone Labs Non-Commercial License | Hugging Face |

## Limitaciones y advertencias

- Licencia no comercial: CircleStone Labs Non-Commercial License restringe el uso comercial del modelo y sus derivados; para uso comercial hay que contactar con CircleStone Labs.
- El modelo es un derivado de NVIDIA Cosmos-Predict2-2B-Text2Image y aplica la NVIDIA Open Model License en la medida en que corresponda a modelos derivados.
- No es un producto oficial de CircleStone Labs LLC y no esta respaldado por dicha entidad.
- El primer uso de cada funcion Core ML puede tardar mucho por la especializacion en dispositivo; el cache lo gestiona el sistema operativo.
- Las diferencias en punto flotante entre rutas (CPU frente a CPU+Neural Engine) pueden alterar una imagen generada con la misma semilla.
- La paridad byte a byte de la cadena 256/512 solo se verifico en un Apple M5 con CPU y Neural Engine; no se ha establecido paridad con inferencia solo CPU ni rendimiento garantizado en iPhone.
- Riesgo de sesgos y alucinaciones visuales propio de modelos generativos text-to-image; no se documentan evaluaciones de sesgo.
- Soporte linguistico limitado a ingles y japones.
- No dispone de benchmarks publicados que permitan estimar calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/namasugi/Anima-Turbo-v1.2b-CoreML-SnapRef
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Licencia CircleStone: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Adaptador SnapRef v3: https://huggingface.co/0ppxnhximxr/snapref-v3
- Documentacion de Core ML (especializacion en dispositivo): https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode
