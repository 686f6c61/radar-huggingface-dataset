# Duflosth/papyri-qwen4-35b-a3b-hebrew-genizah-lora

## Resumen

`papyri-qwen4-35b-a3b-hebrew-genizah-lora` es un adaptador LoRA (QLoRA, rango 16) publicado por Duflosth sobre el modelo multimodal `Qwen/Qwen4-35B-A3B`, orientado a la transcripción diplomática de manuscritos de la Genizah de El Cairo. El adaptador ocupa 136 MB (142.380.136 bytes) y añade 35.566.080 parámetros entrenables distribuidos en 366 módulos LoRA sobre las proyecciones de atención de visión y lenguaje, con los MLP congelados.

El problema que resuelve es concreto: la transcripción HTR (handwritten text recognition) de escritura hebrea medieval —hebreo, arameo, judeoárabe, judeopersa y ladino— sin restaurar lagunas físicas del soporte. El adaptador se entrenó con 628 caras de manuscrito del Princeton Geniza Project (licencia CC0 1.0) emparejadas con transcripciones diplomáticas del PGP, y declara mejoras sustanciales frente al modelo base en cero disparo: el CER diplomático mediano baja del 94,1 % al 43,3 % en el conjunto de validación retenido.

Es relevante ahora porque demuestra que un adaptador de 136 MB sobre un VLM de 35B puede superar a modelos frontera cerrados en un dominio filológico muy especializado y con coste por página muy bajo (aproximadamente 0,02 USD/página según el autor), además de incorporar calibración de incertidumbre por carácter (AUROC 0,728) y una tasa de falsos positivos declarada del 0 % en negativos judeoárabes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, r=16, lora_alpha=32, lora_dropout=0.05) sobre VLM Qwen/Qwen4-35B-A3B; 366 modulos LoRA en proyecciones de atencion de vision y lenguaje, MLP congelados |
| Parametros totales | 35.566.080 parametros entrenables en el adaptador (136 MB); el modelo base Qwen4-35B-A3B no se distribuye en este repositorio |
| Parametros activos | No disponible (el modelo base es de tipo MoE segun su nomenclatura A3B, pero el dato no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado con NF4 4-bit (Unsloth / peft 0.22.0); pesos del adaptador en float32 (732 tensores) |
| Idiomas soportados | Hebreo (he), arameo (arc), judeoarabe (jrb), persa (fa); la model card menciona ademas ladino |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (PEFT), 142.380.136 bytes |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el VLM `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura Qwen4 con mezcla de expertos (la nomenclatura "A3B" indica aproximadamente 3B de parametros activos sobre 35B totales, aunque la model card no detalla la configuracion de expertos ni la longitud de contexto). El ajuste es un QLoRA en precision NF4 de 4 bits mediante Unsloth y PEFT 0.22.0, con rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones de atencion tanto del codificador visual como del modelo de lenguaje; los MLP permanecen congelados.

El conjunto de entrenamiento son 628 caras de manuscrito del Princeton Geniza Project (coleccion ENA, licencia CC0 1.0) emparejadas con transcripciones diplomáticas del PGP, con normalizacion de lagunas al formato `[?]`. Un guardia de componentes conexos basado en Union-Find garantiza que no haya fuga de shelfmarks, PGPIDs ni grupos de imagenes entre entrenamiento y los conjuntos de validacion (80 caras) o los benchmarks de museos no vistos. La perdida de validacion descendio de forma monotona de 3,29186 a 1,71519 (-47,9 %) en 46 pasos de optimizador, con best_epoch = 3,0 y semilla 42. La verificacion de pesos (`adapter_meta.json`) reporta 732 tensores float32, `disk_matches_memory = true`, `max_abs_diff = 0.0` y SHA-1 de estado `801cf8e8fc5334f93036bd46eca9cfa0a293dbdd`.

Una innovacion tecnica destacable es la calibracion de incertidumbre por caracter (`p_char`), que permite al modelo emitir una probabilidad de confianza por caracter transcrito y abstencion limpia ante entradas fuera de dominio, lo que se traduce en una tasa declarada de 0/78 falsos positivos en negativos judeoarabes naturales.

## Capacidades

- Transcripcion diplomatica HTR de manuscritos en escritura hebrea medieval: hebreo, arameo, judeoarabe, judeopersa y ladino.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`): recibe la imagen de la pagina del manuscrito y devuelve texto transcrito.
- Transcripcion estrictamente diplomatica: no restaura lagunas fisicas y normaliza los huecos al formato `[?]`.
- Calibracion de incertidumbre por caracter (`p_char`) con AUROC de 0,728 en validacion retenida.
- Identificacion de manuscritos y transferencia a colecciones no vistas (Recall@1 de 0,600 en museos no vistos).
- Abstencion controlada ante entradas fuera de dominio (0 % de falsos positivos en 78 negativos judeoarabes).
- Capacidades generales heredadas del modelo base Qwen4-35B-A3B (razonamiento, codigo, tool calling, agentes): no detalladas en la model card, por lo que deben verificarse en la documentacion del modelo base.

## Casos de uso

- Catalogacion masiva de fragmentos de la Genizah: el adaptador puede procesar lotes de imagenes de manuscritos y devolver transcripciones diplomaticas con confianza por caracter, lo que permite triaje automatico de miles de caras antes de la revision humana. El autor reporta un barrido de 1.390 caras CC0 del PGP con 19 identificaciones verificadas a ojo y 0 % de FPR.
- Identificacion de manuscritos no catalogados: con Recall@1 de 0,600 en colecciones de museos no vistas (Bodleian, Rylands, CUDL), el modelo sirve para emparejar fragmentos sueltos con obras conocidas y proponer identificaciones de catalogo.
- Reconstruccion de joins fisicos de codices: el caso reportado del join de *Mishneh Torah, Hilchot Shechitah 2* (ENA NS 76.313 y ENA NS 76.360, separados 47 signaturas) muestra su utilidad para detectar fragmentos que pertenecen al mismo codice fisico.
- Revision filologica asistida: investigadores que necesitan una primera transcripcion diplomatica de un fragmento pueden usarla como borrador con marcas de incertidumbre, reduciendo el tiempo de lectura paleografica manual.
- Deteccion de textos minoritarios: el modelo identifica pasajes bilingues hebreo-judeopersas (como el *Libro de Eldad Ha-Dani*, ENA 2627.102) que pasan desapercibidos en catalogaciones generales.
- Digitalizacion de colecciones con presupuesto limitado: el coste declarado de aproximadamente 0,02 USD por pagina lo hace viable para proyectos de humanidades digitales que no pueden pagar inferencia de modelos frontera cerrados a escala.
- Control de calidad en pipelines HTR: la senal `p_char` y la abstencion limpia permiten enrutar automaticamente a revision humana solo las paginas o caracteres con baja confianza.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Benchmark | Metrica | Qwen4-35B-A3B cero disparo | Adaptador | Ganancia |
|---|---|---:|---:|---:|
| Cairo Genizah val_cer retenido (N=80) | CER diplomatico mediano | 94,1 % | 43,3 % | -50,7 pts |
| Cairo Genizah val_cer retenido (N=80) | CER diplomatico medio | 84,0 % | 53,5 % | -30,5 pts |
| Cairo Genizah val_cer retenido (N=80) | Colapso `lacuna_loop` | 48,8 % | 25,0 % | Reducido a la mitad |
| Cairo Genizah val_cer retenido (N=80) | AUROC de calibracion `p_char` | 0,616 | 0,728 | +0,112 |
| Phase XI ENA controles vocalizados y busqueda (218 caras) | Control R@1 / IDs hallados | 16,7 % / 1 | 30,0 % / 2 | +13,3 pts / x2 |
| Phase VII museos no vistos (Bodleian + JRL + CUDL, 192 caras) | Item R@1 / Sig R@1 | 51,4 % / 50,8 % | 60,0 % / 59,0 % | +8,6 / +8,2 pts |
| Phase IX encuadernaciones de Genizah europea (40 caras) | Precision / abstenciones limpias | 100 % / 2 de 2 | 100 % / 2 de 2 | 0 falsos positivos |
| Negativos judeoarabes naturales (N=78) | Tasa de falsos positivos | No disponible | 0 de 78 (0,0 %) | Cero alucinaciones |

Comparacion ciega con VLM frontera en cursiva no canonica de la Genizah: en 11 paginas no vistas de Manchester Rylands, el adaptador logra un CER medio del 40,8 % frente al 61,8 % CER de Gemini `4-neon-xhigh` en `JRL A 904`, una diferencia de 21 puntos de error a aproximadamente 0,02 USD por pagina.

## Requisitos de hardware

- El adaptador pesa 136 MB, pero requiere cargar el modelo base `Qwen/Qwen4-35B-A3B` completo para inferencia.
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Por el tamano del modelo base (35B parametros totales, ~3B activos) y el entrenamiento en NF4 4-bit, se espera que la inferencia en 4 bits requiera del orden de 20-25 GB de VRAM, aunque este dato no esta confirmado en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en A100 40/80 GB, H100 y, en cuantizacion 4-bit, potencialmente en RTX 4090 (24 GB), aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: el ejemplo de uso de la model card emplea `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `peft` (`PeftModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor cita un coste aproximado de 0,02 USD por pagina, sin detallar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| papyri-qwen4-35b-a3b-hebrew-genizah-lora | Adaptador de 35,6M sobre base de 35B (A3B) | No disponible | HTR diplomatico de Genizah | BSD-3-Clause | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | VLM generalista | No disponible en la informacion proporcionada | Hugging Face |
| Gemini `4-neon-xhigh` (referencia del autor) | No disponible | No disponible | VLM frontera cerrado | Propietaria | API |
| Adaptadores HTR de Genizah alternativos | No disponible | No disponible | HTR de manuscritos hebreos | No disponible | No disponible |

No se dispone de datos publicados de otros adaptadores comparables de HTR diplomatico de la Genizah en la informacion proporcionada; la unica comparacion cuantitativa disponible es la que el autor realiza frente al modelo base y frente a Gemini `4-neon-xhigh`.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false` en el model-index; no han sido verificados de forma independiente.
- El CER diplomatico mediano de 43,3 % sigue siendo alto en terminos absolutos: la salida requiere revision humana para cualquier uso filologico serio.
- El adaptador se entreno exclusivamente con 628 caras del Princeton Geniza Project (coleccion ENA); su generalizacion a otras colecciones esta respaldada solo por los benchmarks de museos no vistos (Recall@1 de 0,600), no por transcripcion completa.
- El modelo esta disenado para transcripcion diplomatica estricta: no restaura lagunas fisicas y puede no ser adecuado para tareas que requieran reconstruccion textual.
- La model card advierte explicitamente sobre la necesidad de calibracion nula semitica en el prompt de sistema; sin ella, el comportamiento puede degradarse.
- Riesgo de alucinacion: el autor reporta 0 % de FPR en 78 negativos judeoarabes, pero no hay datos sobre alucinacion en otros dominios o idiomas.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- No hay informacion sobre sesgos, longitud de contexto efectiva ni comportamiento en idiomas distintos de los semiticos listados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Duflosth/papyri-qwen4-35b-a3b-hebrew-genizah-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del proyecto papyri-philology: https://github.com/Duflosth/papyri-philology
- Princeton Geniza Project (fuente de datos CC0 1.0): no se proporciona URL directa en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
