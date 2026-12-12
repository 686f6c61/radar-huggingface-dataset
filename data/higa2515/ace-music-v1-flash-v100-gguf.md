# higa2515/ACE-Music-V1-Flash-v100-GGUF

## Resumen

ACE-Music-V1-Flash es un modelo de generación de música a partir de texto (text-to-audio) desarrollado por ACE-Music. El repositorio aquí descrito, `higa2515/ACE-Music-V1-Flash-v100-GGUF`, no es un modelo nuevo, sino una conversión de formato de los pesos oficiales a GGUF en FP16/FP32, empaquetada como directorio de modelo listo para usar con el fork específico para NVIDIA Tesla V100 (`sm_70`) del repositorio `kuraneko1/ACE-Music-V1-Flash-v100`. El autor de la conversión es higa2515.

La motivación de esta conversión es puramente de compatibilidad hardware: la Tesla V100 no dispone de instrucciones ni Tensor Cores BF16, por lo que ejecutar los pesos originales en BF16 obliga a un fallback software a FP32 o provoca fallos de kernel. Al almacenar los pesos como F16 (y F32 donde es necesario), la inferencia se ejecuta de forma nativa sobre los Tensor Cores FP16 de Volta con acumulación FP32, sin conversión en tiempo de ejecución.

El modelo base combina varios componentes: un modelo de lenguaje (LM), un drafter para decodificación especulativa, un DiT (Diffusion Transformer) y un decodificador de audio. El total de pesos en safetensors es de 181.078.274 parámetros y el repositorio GGUF ocupa 12,4 GB (11,54 GiB de pesos no cuantizados). La licencia es la ACE Music v1 Flash Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal text-to-audio con LM + drafter (decodificacion especulativa) + DiT + AudioDecoder |
| Parametros totales | 181.078.274 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No es cuantizacion con perdida: F16 (152 tensores LM) + F32 (136), F16 (40) + F32 (23) drafter, F16 (571) + F32 (431) DiT, F16 (28) + F32 (40) decoder |
| Idiomas soportados | no disponible |
| Licencia | ACE Music v1 Flash Community License Agreement (etiquetada como `other`) |
| Formato de pesos | GGUF (F16/F32), con tokenizer y config incluidos |
| Tamano del repo | 12,4 GB (11,54 GiB de pesos GGUF) |
| Hardware objetivo | NVIDIA Volta `sm_70` (Tesla V100 32GB/16GB, PG500-216) |
| Libreria | `ace-music` |
| Pipeline | text-to-audio |

## Arquitectura y entrenamiento

El modelo base ACE-Music-V1-Flash es un sistema de generacion de musica condicionado por texto compuesto por cuatro modulos: un modelo de lenguaje (LM) que actua como generador principal de la representacion musical, un drafter que habilita decodificacion especulativa, un DiT (Diffusion Transformer) que produce 750 frames por cada 30 s de audio y un AudioDecoder que sintetiza audio estereo a 48 kHz. Esta conversion no ha reentrenado, ajustado ni cuantizado con perdida los pesos: solo cambia el formato de almacenamiento de BF16 a F16/F32 para que carguen directamente en VRAM de Volta.

La innovacion tecnica destacable de este paquete es la conversion de formato orientada a hardware: el LM se almacena como 152 tensores F16 y 136 F32; el drafter, 40 F16 y 23 F32; el DiT, 571 F16 y 431 F32; y el AudioDecoder, 28 F16 y 40 F32. El uso de decodificacion especulativa (parametros `--draft-text 7 --draft-music 7`) acelera la generacion del LM hasta 240 tok/s en V100. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en el modelo base.

## Capacidades

- Generacion de musica a partir de descripciones de texto (text-to-audio), con salida estereo a 48 kHz.
- Generacion de pistas de 30 s en aproximadamente 6 s de computo total en Tesla V100 (5,0x tiempo real).
- Decodificacion especulativa con drafter dedicado para el LM (hasta ~245 tok/s en musica).
- Pipeline de difusion (DiT) para la sintesis de frames de audio (942 frames/s, 37,7x tiempo real).
- Decodificador de audio rapido (23,4x tiempo real).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio de entrada ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de bandas sonoras para prototipos de videojuegos: el modelo produce pistas de 30 s a partir de prompts de texto en unos 6 s de computo en V100, lo que permite iterar rapidamente sobre variaciones musicales.
- Creacion de musica de fondo para videos y podcasts: la salida estereo a 48 kHz y la velocidad de 5x tiempo real permiten generar varias candidatas por minuto en una sola GPU.
- Investigacion en generacion musical: el pipeline LM + DiT + decoder es un caso de estudio para experimentar con decodificacion especulativa y difusion aplicada a audio.
- Despliegue en infraestructura legacy con Tesla V100: organizaciones con V100 en sus racks pueden ejecutar el modelo sin cambiar de hardware, algo imposible con los pesos BF16 oficiales.
- Aumento de datasets musicales: generacion masiva de clips cortos para entrenar o evaluar otros sistemas de audio.
- Demos interactivas de text-to-music: con 15,4 GiB de VRAM residente cabe en una V100 de 32 GB dejando ~16 GB libres para el resto del sistema.
- Evaluacion comparativa de backends: util para medir el impacto del fork `sm_70` frente al upstream oficial (hasta 17,9x de mejora total reportada).

## Benchmarks y rendimiento

Datos de velocidad medidos por el autor en Tesla V100 (`sm_70`, cancion de 30 s, FP16, `--draft-text 7 --draft-music 7`, commit `d97f66e`):

| Etapa | Upstream oficial (`54cc099`) | Fork V100 (`d97f66e`) | Velocidad fork | Mejora |
|---|---|---|---|---|
| LM (937 tokens) | 9,911 s (95 tok/s) | 3,910 s | 240 tok/s (~245 tok/s en musica) | 2,53x |
| DiT (750 frames) | Crashea (`sm_70` no soportado) | 0,796 s | 37,7x tiempo real (942 frames/s) | Corrige el crash |
| AudioDecoder (30 s estereo 48 kHz) | 97,342 s (0,31x RT) | 1,284 s | 23,4x tiempo real | 75,8x |
| Total (30 s de cancion) | No aplica (107,25 s+, DiT cae) | 5,990 s | 5,0x tiempo real | >17,9x |

No se han publicado resultados de benchmarks de calidad musical (FAD, MOS, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM residente total medida en Tesla V100: 15.744 MiB (~15,4 GiB), repartidos en `acemusic-audio` (DiT + AudioDecoder, 7.836 MiB) y `acemusic-lm` (LM + drafter + KV cache + Markov GPU, 7.600 MiB); `--vocab-only` ocupa 308 MiB.
- GPU objetivo: NVIDIA Tesla V100 32GB y PG500-216 (cabe con ~16 GB de margen); V100 16GB funciona con `--staged` (offloading por etapas a plena calidad FP16).
- GPUs no recomendadas: Ampere (`sm_80`), Ada (`sm_89`), Hopper (`sm_90`) y Blackwell (`sm_100+`) ya soportan BF16 nativo y MMA FlashAttention; en esas GPUs conviene usar el release oficial del modelo base.
- Despliegue: backend `cpp` con `acemusic serve --backend cpp --lm-backend cpp --bits 16`; requiere el fork `kuraneko1/ACE-Music-V1-Flash-v100`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 5,0x tiempo real en generacion de 30 s de audio; 240 tok/s en el LM; 942 frames/s en el DiT; 23,4x tiempo real en el decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash (oficial) | 181 M | no disponible | safetensors BF16 | ACE Music v1 Flash Community | GPUs con BF16 (Ampere+) |
| ACE-Music-V1-Flash-v100-GGUF (este repo) | 181 M | no disponible | GGUF F16/F32 | ACE Music v1 Flash Community | Volta `sm_70` |
| Otros modelos text-to-music open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo nuevo ni un fine-tuning: es una conversion de formato sin cambios en los pesos; la calidad musical es identica a la del modelo base.
- El paquete esta pensado exclusivamente para Volta (`sm_70`); usarlo en GPUs mas nuevas no aporta ninguna ventaja y desaprovecha BF16 y FlashAttention nativos.
- En V100 de 16 GB la ejecucion residente es ajustada; es necesario usar `--staged`, lo que reduce el rendimiento.
- La licencia ACE Music v1 Flash Community License Agreement impone condiciones especificas para uso comercial; debe revisarse el archivo `LICENSE` antes de cualquier despliegue productivo. El codigo acompanante es Apache-2.0.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del modelo base.
- Riesgo de que los prompts de texto produzcan resultados musicales fuera de lo esperado; no hay datos publicados de evaluacion subjetiva.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre su funcionamiento.
- Depende de un fork de terceros (`kuraneko1/ACE-Music-V1-Flash-v100`) para funcionar; el soporte y mantenimiento de ese fork no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/higa2515/ACE-Music-V1-Flash-v100-GGUF
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Fork para V100: https://github.com/kuraneko1/ACE-Music-V1-Flash-v100
- Licencia: archivo `LICENSE` dentro del repositorio
- Codigo acompanante (Apache-2.0): `LICENSE-APACHE-2.0.txt` dentro del repositorio
