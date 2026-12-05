# fihriaLab/fihrIA-ASR-0.6B

## Resumen

fihrIA-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos especializado en dariya, el árabe dialectal marroquí. Lo desarrolla fihriaLab y se construye como un ajuste fino del modelo Qwen3-ASR-0.6B de Alibaba Qwen, reutilizando su arquitectura multimodal de audio (codificador de audio, proyector multimodal y modelo de lenguaje) e incorporando un tokenizador compartido de 89.000 tokens entrenado para dariya.

El modelo resuelve un problema concreto: la transcripción fiable de habla marroquí natural, que con frecuencia mezcla dariya con palabras en francés e inglés (code-switching). A diferencia de sistemas multilingües genéricos, genera directamente texto en escritura árabe adaptado a las estructuras lingüísticas locales. Forma parte de una familia de dos tamaños (0.6B y 1.7B) evaluada bajo un protocolo unificado, donde el 0.6B se orienta a despliegue ligero y en tiempo real.

Con 717.979.648 parámetros reales y pesos en BF16, el modelo ocupa 1,44 GB y está pensado para inferencia en GPU (unos 4 GB de VRAM). Su relevancia actual radica en que ofrece un rendimiento competitivo frente a sistemas mucho mayores: según la model card, alcanza un 7,1 % de SER medio en datos reservados, por debajo del 8,4 % de Voxtral Mini 4B de Mistral, con una licencia Apache 2.0 permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_asr (codificador de audio + proyector multimodal + modelo de lenguaje) |
| Parámetros totales | 717.979.648 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (repo principal); Q4_K_M en la build GGUF |
| Idiomas soportados | ar, ary (dariya marroquí, con code-switching francés/inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, que combina un codificador de audio, un proyector multimodal que alinea las representaciones acústicas con el espacio del modelo de lenguaje y un decodificador de lenguaje. El repositorio incluye los pesos completos en BF16 de los tres componentes (1,44 GB en total) junto con las configuraciones de modelo, generación y extractor de características de audio.

El ajuste fino parte de Qwen/Qwen3-ASR-0.6B y utiliza un tokenizador compartido de 89.000 tokens específico para dariya, común a toda la familia fihrIA-ASR. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el tratamiento explícito del code-switching: el modelo transcribe de forma nativa frases que mezclan dariya con francés e inglés, y produce directamente escritura árabe optimizada para las estructuras locales. La inferencia se ejecuta mediante el paquete `qwen-asr`, que registra la arquitectura `qwen3_asr` en transformers y ofrece backends para transformers y vLLM.

## Capacidades

- Reconocimiento automático del habla en dariya marroquí con salida en escritura árabe.
- Manejo robusto de code-switching: transcribe frases mixtas con palabras en francés e inglés embebidas en dariya.
- Transcripción y formateo directo en escritura árabe adaptado a la lingüística local.
- Inferencia en tiempo real en CPU de portátil mediante la build GGUF Q4 (5,98× tiempo real).
- Alto rendimiento en GPU: 255× tiempo real en una H100 con pesos BF16.
- Soporte de batching y alto throughput mediante el backend vLLM (`qwen-asr[vllm]`).
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en dariya: el modelo convierte audio de conversaciones naturales marroquíes en texto árabe, gestionando las mezclas habituales con francés e inglés sin necesidad de postprocesado.
- Subtitulado y transcripción de contenido audiovisual: permite generar subtítulos para vídeos, pódcast o programas en dariya, con la build GGUF ejecutándose en tiempo real en CPU para flujos de trabajo sin GPU.
- Atención al cliente por voz: integrado en un pipeline de ASR, transcribe las llamadas de usuarios marroquíes para su análisis, enrutamiento o registro, aprovechando su robustez ante code-switching.
- Aplicaciones móviles y de borde: el tamaño de 0,6B y la cuantización Q4 (721 MB) permiten desplegar transcripción en dispositivos con recursos limitados o en portátiles estándar.
- Investigación lingüística y creación de corpus: facilita la transcripción masiva de grabaciones en dariya para construir datasets anotados, con salida directa en escritura árabe.
- Procesamiento por lotes a gran escala: con el backend vLLM y batching en GPU, el modelo alcanza 255× tiempo real en una H100, adecuado para transcribir archivos de audio voluminosos en servidores.
- Accesibilidad: conversión de voz a texto en árabe para personas con discapacidad auditiva en contextos donde se habla dariya.

## Benchmarks y rendimiento

Datos publicados en la model card (SER y CER: menor es mejor; throughput: mayor es mejor):

| Métrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Mistral Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| SER medio en reservado ↓ | 7,1 % | 6,1 % | 8,4 % | 11,2 % |
| DarijaCS CER ↓ (Prism / Probe, BF16) | 7,98 / 9,80 % | 6,24 / 8,71 % | 6,68 / 9,69 % | 10,27 / 14,93 % |
| Throughput en H100 ↑ | 255× tiempo real | 243× tiempo real | 34× | 147× |
| CPU de portátil, Q4 ↑ | 5,98× | no disponible | no disponible | 3,06× |
| Huella BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | no disponible | no disponible |

Las cifras Q4 de CER publicadas para las builds GGUF son 7,98 / 9,84 % (0.6B) y 6,54 / 9,23 % (1.7B). Los números de datos reservados corresponden a la media de cuatro jueces LLM independientes sobre 508 clips; las cifras de DarijaCS de Voxtral son las publicadas por Mistral y el resto son reruns de fihriaLab sobre los mismos clips.

## Requisitos de hardware

- VRAM estimada: unos 4 GB para BF16 en el 0.6B (1,44 GB de pesos más caché KV y activaciones); 8 GB es cómodo para batching. El 1.7B requiere unos 8 GB.
- GPU recomendadas: NVIDIA con CUDA (H100 para máximo throughput, 255× tiempo real); cualquier GPU con al menos 4-8 GB de VRAM para el 0.6B.
- GPU de consumo: el 0.6B en BF16 cabe en tarjetas con 8 GB o más; para CPU se recomienda la build GGUF Q4 (721 MB).
- Opciones de despliegue: `qwen-asr==0.0.6` con backend transformers; `qwen-asr[vllm]==0.0.6` para batching y alto throughput; llama.cpp con la build GGUF para CPU.
- Latencia y throughput: 255× tiempo real en H100 (BF16); 5,98× tiempo real en CPU de portátil con Q4. La inferencia BF16 en CPU es muy inferior al tiempo real y no se recomienda.
- Espacio en disco: prever unos 6 GB para el entorno virtual, ya que `qwen-asr==0.0.6` instala la build CUDA de PyTorch por defecto (ruedas CUDA 13.2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SER medio ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fihrIA-ASR-0.6B | 0,72B | no disponible | 7,1 % | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| fihrIA-ASR-1.7B | 1,7B (aprox.) | no disponible | 6,1 % | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Mistral Voxtral Mini 4B | 4B (aprox.) | no disponible | 8,4 % | no disponible | no disponible |
| MoulSot 1.7B | 1,7B (aprox.) | no disponible | 11,2 % | no disponible | no disponible |

El 0.6B supera en precisión a Voxtral Mini 4B pese a ser aproximadamente siete veces menor, y lo hace con una ventaja de throughput de 7,5× en H100. Frente a MoulSot 1.7B, ofrece mejor SER con la mitad de parámetros.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para dariya (ary) y árabe; no es un modelo ASR multilingüe general y su rendimiento en otros idiomas no está documentado.
- La inferencia BF16 en CPU es impracticable; para CPU es obligatorio usar la build GGUF.
- La model card no documenta sesgos conocidos, tasas de alucinación ni el volumen y composición de los datos de entrenamiento, lo que limita la evaluación de riesgos.
- El rendimiento se ha medido sobre 508 clips con jueces LLM; puede no generalizar a dominios muy distintos (audio ruidoso, acentos regionales no representados, jerga técnica).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR del que deriva.
- Requiere Python 3.10-3.12 y una GPU NVIDIA con CUDA para la ruta BF16; el entorno virtual ocupa unos 6 GB en disco.
- No se documentan capacidades de tool calling, agentes ni procesamiento multimodal más allá del audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Build GGUF del 0.6B: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- Modelo 1.7B (safetensors): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Modelo 1.7B (GGUF): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- Demo en vivo (Space): https://huggingface.co/spaces/fihria/fihrIA-ASR-Demo
- Repositorio de inferencia qwen-asr: https://github.com/QwenLM/Qwen3-ASR
- PyTorch (ruedas CUDA): https://pytorch.org/get-started/locally/
