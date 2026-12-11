# mgcrea/pupitre-models

## Resumen

Pupitre models es un repositorio de modelos convertidos para Pupitre, una aplicación de macOS orientada a la práctica de piano con canciones. No se trata de un modelo de lenguaje, sino de un paquete de pesos de separación de fuentes de audio derivados de Hybrid Transformer Demucs (HTDemucs) de Meta, adaptados a los formatos MLX y Core ML para su ejecución nativa en hardware Apple. El repositorio lo mantiene el desarrollador mgcrea y se distribuye bajo licencia MIT.

El modelo principal es htdemucs-6s, una variante de Demucs que separa una mezcla musical en seis pistas: batería, bajo, otros, voz, guitarra y piano. Esta separación de seis tallos resulta especialmente útil para aplicaciones de práctica instrumental, ya que permite aislar la parte de piano o silenciar la pista de voz para tocar sobre la base. El repositorio incluye dos conversiones: una en MLX safetensors en FP32 de 110 MB y otra en Core ML también en FP32 de 355 MB, esta última ya en desuso dentro de la aplicación.

La relevancia de este repositorio es acotada y práctica: ofrece pesos listos para usar en el ecosistema Apple (MLX y Core ML) con verificación de integridad mediante SHA-256 y fijación a un commit concreto, lo que facilita la reproducibilidad en una app de escritorio. No aporta innovaciones arquitectónicas propias, sino una conversión y empaquetado de un modelo de investigación existente para un caso de uso muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (HTDemucs), separacion de fuentes de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio) |
| Tipos de cuantizacion | FP32 (unica precision publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (repositorio); licencia de los pesos originales indicada en el README de cada carpeta |
| Formato de pesos | MLX safetensors y Core ML |

## Arquitectura y entrenamiento

La arquitectura subyacente es Hybrid Transformer Demucs de Meta, un modelo de separación de fuentes musicales que combina un encoder/decoder convolucional con componentes de tipo transformer para modelar dependencias de largo alcance en la señal de audio. La variante 6s amplía la salida a seis tallos (batería, bajo, otros, voz, guitarra y piano) frente a los cuatro habituales de Demucs. El repositorio no documenta detalles de entrenamiento propios: los pesos proceden del modelo original de Meta y aquí solo se han convertido de formato.

La contribución técnica del repositorio es la conversión a MLX safetensors y a Core ML, con verificación de la conversión frente al modelo original y comprobación de tamaño y SHA-256 de cada fichero. La aplicación fija las descargas a un commit concreto, lo que garantiza que los pesos no cambien de forma silenciosa. No se documentan procesos de RLHF, DPO ni datos de entrenamiento adicionales en la información disponible.

## Capacidades

- Separación de audio musical en seis tallos: batería, bajo, otros, voz, guitarra y piano.
- Ejecución nativa en el ecosistema Apple mediante MLX safetensors y Core ML.
- Verificación de integridad de los pesos por tamaño y SHA-256, con descarga fijada a commit.
- Integración pensada para una app de escritorio de práctica de piano (Pupitre).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Práctica de piano sobre canciones: la app puede aislar el tallo de piano o silenciarlo para que el usuario toque sobre la mezcla restante, aprovechando la separación en seis pistas.
- Karaoke o práctica vocal: silenciar el tallo de voz permite cantar sobre la instrumentación original sin necesidad de pistas pregrabadas.
- Estudio de arreglos musicales: separar guitarra y piano por separado facilita transcribir o analizar cada parte instrumental de forma aislada.
- Producción de remixes y edición: obtener tallos independientes de batería y bajo permite reequilibrar la mezcla o sustituir elementos sin acceso a las pistas originales.
- Aprendizaje y educación musical: un profesor puede generar versiones sin un instrumento concreto para que el alumno lo toque encima, usando los pesos MLX en un Mac.
- Desarrollo de apps de audio en macOS: integración de los pesos Core ML o MLX en pipelines locales de procesamiento de audio sin depender de servicios en la nube, con verificación de integridad de los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso MLX en FP32 ocupa 110 MB y el paquete Core ML 355 MB, por lo que el consumo de memoria es reducido en comparación con modelos de lenguaje.
- GPU recomendadas: hardware Apple con soporte MLX o Core ML (chips de la serie M); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos, aunque la compatibilidad depende del soporte de MLX y Core ML en el equipo.
- Opciones de despliegue: MLX (safetensors) y Core ML; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pupitre models (htdemucs-6s) | no disponible | no aplica | Separacion de fuentes, 6 tallos | MIT | MLX y Core ML en Hugging Face |
| Demucs original (Meta) | no disponible | no aplica | Separacion de fuentes, 4 tallos | no disponible en la informacion | Pesos originales de Meta |
| Otras variantes de Demucs | no disponible | no aplica | Separacion de fuentes | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no sirve para generación de texto, código ni tareas de razonamiento.
- Solo se publica precisión FP32; no hay versiones cuantizadas ni de menor huella de memoria.
- La variante Core ML está marcada como en desuso por la propia aplicación, por lo que su mantenimiento futuro no está garantizado.
- La calidad de la separación depende del modelo original de Meta; el repositorio no documenta métricas propias de calidad (SDR, SIR u otras).
- La licencia MIT del repositorio no sustituye a la licencia de los pesos originales; el README de cada carpeta indica la licencia y atribución requeridas, que deben revisarse antes de uso comercial.
- El repositorio tiene un volumen de descargas y likes muy bajo, lo que reduce la validación comunitaria y el soporte.
- No se documentan idiomas ni sesgos porque el modelo no procesa lenguaje natural.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mgcrea/pupitre-models
- Modelo original Hybrid Transformer Demucs (Meta): no disponible en la informacion proporcionada
- Documentación de MLX: no disponible en la informacion proporcionada
- Documentación de Core ML: no disponible en la informacion proporcionada
