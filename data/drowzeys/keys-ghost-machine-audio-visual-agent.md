# drowzeys/keys-ghost-machine-audio-visual-agent

## Resumen

Keys Ghost Machine es un agente audio/visual construido sobre TensorFold que integra síntesis de voz mediante Fish Audio Drama 3, un modelo de text-to-speech. El repositorio, publicado por el usuario drowzeys, no contiene un modelo de lenguaje ni un sistema completo de pesos, sino un conjunto de catorce voces con nombre propio (siendo Vesper la voz por defecto de Boo, el agente) empaquetadas para su uso con Drama 3. El tamaño del repositorio es de 0.0 GB, lo que sugiere que los pesos reales residen en el modelo base o se descargan aparte.

El proyecto se presenta como un agente conversacional multimodal llamado Boo, que combina reconocimiento de voz (Parakeet), razonamiento (Bolt, un modelo Nemotron de 74B con 9B activos), visión (Cosmos3-Edge) y síntesis de voz (Drama 3, con Kokoro-82M como alternativa ligera). Las voces aquí publicadas están pensadas para el motor de TTS Drama 3 sobre TensorFold 1.1.5, con builds específicos para DGX Spark, Mac Apple Silicon y CUDA.

La relevancia de esta ficha es limitada como modelo aislado: se trata de un artefacto de voces y configuración de un agente mayor, no de un modelo entrenado desde cero. La licencia es la Fish Audio Community License, que restringe el uso comercial, y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en Drama 3 (arquitectura del modelo base no detallada en la informacion disponible) |
| Parametros totales | no disponible (Drama 3 base; el repo de voces no declara parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4 (checkpoint pruned) mencionado para Drama 3 en Mac; no se detallan otras |
| Idiomas soportados | en (ingles) |
| Licencia | fish-audio-community-license (other) |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos en el modelo base) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de Drama 3 ni el proceso de entrenamiento de las voces. La model card describe el uso de un checkpoint NVFP4 pruned sobre Metal para Drama 3 en Mac, y menciona un motor propietario de TensorFold (versiones 1.1.4-keys.1 y 1.1.5) que optimiza la latencia del primer audio en una voz con nombre. No se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable no está en el modelo de voces sino en la infraestructura: el motor de TensorFold reutiliza el prefill de referencia de una voz para reducir el tiempo hasta el primer audio (67–79 ms en el motor keys frente a 107–343 ms en el stock 1.1.5). También se documenta un kernel de una fila para Drama 3 y ajustes de cuBLASLt 13.1 en Docker. El agente completo integra Bolt (Nemotron 74B-A9B), Cosmos3-Edge para cámara, Parakeet para ASR y Kokoro-82M como voz ligera opcional.

## Capacidades

- Síntesis de voz en inglés con catorce voces con nombre propio (Vesper por defecto).
- Integración como capa de voz de un agente audio/visual (Boo) con respuestas habladas.
- Alternativa de voz ligera mediante Kokoro-82M (Apache-2.0), con voces como bf_emma y af_heart.
- Conmutación Full/Lite por conversación en la interfaz del agente.
- Soporte de despliegue en DGX Spark, Mac Apple Silicon (macOS 26+) y CUDA/Docker.
- No se documentan tool calling, function calling ni razonamiento multi-paso en este repositorio de voces.
- No se documentan capacidades multilingües más allá del inglés.
- No se documentan modos de pensamiento, visión ni audio de entrada en el propio repo de voces.

## Casos de uso

- Agente conversacional por voz: las voces permiten que Boo responda hablando en inglés con latencia de primer audio de 67–79 ms en Mac con el motor keys, adecuado para diálogo en tiempo real.
- Asistente en hardware de borde: el despliegue en DGX Spark con Drama 3 ofrece respuestas voz a voz de 0,47–0,55 s, útil para prototipos de asistente local sin nube.
- Demostraciones de agente multimodal: combinando Bolt, Cosmos3-Edge y Parakeet, las voces sirven para presentar un agente que ve, entiende y habla en una sola máquina.
- Entornos con memoria limitada: la variante Kokoro Lite reduce el uso en unos 40 GB en DGX Spark y responde en 0,33–0,40 s, apropiada para equipos que comparten memoria con otras cargas.
- Pruebas de UX de voz: el conmutador Full/Lite por conversación permite comparar calidad y latencia de dos motores TTS en la misma sesión.
- Investigación en TTS comparativo: el repositorio facilita evaluar Drama 3 frente a Kokoro-82M en el mismo pipeline de agente, con métricas de latencia documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de latencia:

| Metrica | Valor |
|---|---|
| Primer audio, Drama 3 en Mac (motor keys 1.1.4) | 67–79 ms (en conversacion); ~60 ms en caliente |
| Primer audio, Drama 3 en Mac (stock 1.1.5) | 107–343 ms |
| Primer audio, Bolt en DGX Spark | 77–81 ms |
| Primer audio, Cosmos3-Edge | 78 ms |
| Voz a voz, Drama 3 Full en DGX Spark | 0,47–0,55 s (antes 1,0–1,1 s) |
| Voz a voz, Kokoro Lite en DGX Spark | 0,33–0,40 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; Drama 3 en 4-bit NVFP4 se usa en Mac y DGX Spark.
- DGX Spark: Drama 3 Full requiere aproximadamente 48 GB de memoria libre para la instalación Lite; Lite ahorra unos 40 GB frente a Full.
- Mac Apple Silicon: macOS 26+, 96 GB recomendados y 64 GB ajustados para la variante Lite.
- GPU recomendadas: DGX Spark (CUDA), Apple Silicon (Metal) y CUDA genérica mediante Docker con `--gpus all`.
- Cabe en GPU de consumo: no se documenta soporte para RTX 4090 u otras GPU de consumo; el foco está en DGX Spark y Mac.
- Opciones de despliegue: instalador `install.sh` con `--voice lite|full|both`, Docker (`ghcr.io/drowzeys/keys-ghost-machine-audio-visual-agent:0.3.0`) y el comando `kgm` para gestión.
- Latencia y throughput: primer audio de 60–81 ms y voz a voz de 0,33–0,77 s según motor y hardware; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Keys Ghost Machine (voces Drama 3) | no disponible | no disponible | fish-audio-community-license | Hugging Face, 0 descargas | Voces para agente Boo, solo ingles |
| Kokoro-82M | 82M | no disponible | Apache-2.0 | Hugging Face (hexgrad) | Voz ligera, licencia permisiva, sin clonacion ni emocion |
| Fish Audio Drama 3 (base) | no disponible | no disponible | fish-audio-community-license | Hugging Face (fishaudio) | Modelo base sobre el que se construyen las voces |

## Limitaciones y advertencias

- El repositorio no contiene pesos propios (0.0 GB); depende del modelo base fishaudio/drama-3 y de la infraestructura TensorFold.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- La licencia Fish Audio Community License restringe el uso comercial; revisar el enlace de licencia antes de desplegar en producción.
- Kokoro Lite no ofrece clonación de voz, control de emoción ni las catorce voces de Drama 3.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un sistema de voz sobre un agente LLM, hereda los sesgos del modelo de razonamiento (Bolt).
- Requisitos de hardware elevados (DGX Spark o Mac de gama alta); no hay soporte documentado para GPU de consumo.
- El proyecto está en versión 0.3.0 con historial de correcciones (v0.2.1, v0.2.2) que indican inestabilidad temprana en instalaciones y Docker.
- Cero descargas y un solo like sugieren adopción muy limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/drowzeys/keys-ghost-machine-audio-visual-agent
- Modelo base Drama 3: https://huggingface.co/fishaudio/drama-3
- Repositorio del agente: https://github.com/drowzeys/keys-ghost-machine-audio-visual-agent
- TensorFold: https://github.com/ashhart/TensorFold
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Instalador: https://raw.githubusercontent.com/drowzeys/keys-ghost-machine-audio-visual-agent/main/install.sh
- Imagen Docker: ghcr.io/drowzeys/keys-ghost-machine-audio-visual-agent:0.3.0
