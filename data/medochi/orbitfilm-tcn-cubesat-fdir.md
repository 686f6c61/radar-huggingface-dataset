# Medochi/OrbitFiLM-TCN-CubeSat-FDIR

## Resumen

OrbitFiLM-TCN v2.1 es un modelo de deteccion, aislamiento y recuperacion de fallos (FDIR) y gestion de salud y pronostico (PHM) disenado para CubeSats, desarrollado por Medochi (Mohammed-gamil). No es un modelo de lenguaje: es una red neuronal temporal condicionada por contexto orbital que procesa 32 canales de telemetria a 1 Hz de cuatro subsistemas (EPS, ADCS, THM y OBC) para detectar anomalias, aislar fallos e inferir degradaciones incipientes.

Su relevancia radica en que se ejecuta de extremo a extremo en un microcontrolador ARM Cortex-M3 sin FPU (STM32F103C8T6, 64 KB de Flash y 20 KB de SRAM), con un ELF completo de 22,49 KB de Flash y 16,33 KB de SRAM. Esto habilita FDIR autonomo a bordo de satelites de bajo coste sin depender de enlace con estaciones terrenas.

El checkpoint se distribuye como PyTorch INT8 con entrenamiento consciente de cuantizacion (QAT) y como cabecera C99 lista para despliegue bare-metal. La licencia es Apache 2.0 con atribucion obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN (red convolucional temporal) con modulacion FiLM condicionada por contexto orbital |
| Parametros totales | no disponible (checkpoint INT8 de 51.614 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana temporal de 8 lags (Spectral Guard PCA); sin contexto de texto |
| Tipos de cuantizacion | INT8 QAT (escalas Q11/Q3), exportacion a C99 |
| Idiomas soportados | en (metadatos de la model card; el modelo procesa telemetria numerica) |
| Licencia | Apache 2.0 con atribucion obligatoria (NOTICE, Copyright 2026 Mohammed-gamil) |
| Formato de pesos | `.pt` (PyTorch INT8 QAT) y `.h` (C99 bare-metal) |

## Arquitectura y entrenamiento

La arquitectura combina una red convolucional temporal (TCN) con modulacion FiLM (Feature-wise Linear Modulation) condicionada por un vector de contexto orbital de 10 dimensiones (`c_orb`), disenado sin fuga de informacion. Procesa 32 canales de telemetria a 1 Hz de los subsistemas EPS, ADCS, THM y OBC. Incorpora matrices de Mahalanobis con shrinkage y un subespacio PCA de 8 lags ("Spectral Guard") para el aislamiento y la deteccion de deriva multicanal. Un contador de persistencia con tope gestiona fallos intermitentes.

El entrenamiento emplea cuantizacion consciente (QAT) en INT8 para permitir la exportacion directa a Cortex-M3 sin FPU. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni el uso de RLHF o DPO, dado que no es un modelo de lenguaje y la model card no detalla el corpus de entrenamiento mas alla de la telemetria de misiones y datos de vuelo.

## Capacidades

- Deteccion de anomalias en telemetria de satelite con tasa de falsos positivos de 0,17 % (1 orbita de calibracion) y 0,38 % (zero-shot puro).
- Aislamiento de fallos por subsistema (EPS, ADCS, THM, OBC).
- Pronostico temprano de degradacion lenta: 139,0 s de adelanto medio en rampas graduales.
- Deteccion de deriva multicanal compuesta (50,0 % a 1,5 sigma y 62,5 % a 2,0 sigma).
- Recuperacion de fallos intermitentes con recall del 100 % en rafagas de 20 s.
- Condicionamiento orbital para adaptar el comportamiento segun la orbita (incluye modo `c_orb=0` para misiones sin contexto).
- Inferencia bare-metal en Cortex-M3 a 72 MHz con 23,90 ms por ventana de 600 frames y paridad del 99,83 % frente a PyTorch.
- Soporte de transferencia a dominios externos (ESA OPS-SAT, NASA SMAP y MSL).

## Casos de uso

- FDIR autonomo a bordo de CubeSats: el modelo se ejecuta en el STM32F103C8T6 del satelite y detecta fallos en tiempo real (2,39 % del presupuesto de CPU a 1 Hz), permitiendo recuperacion sin intervencion de la estacion terrena.
- Monitorizacion de degradacion de baterias y paneles solares (EPS): el pronostico con 139 s de adelanto permite activar modos de bajo consumo antes de que la degradacion afecte al servicio.
- Deteccion de deriva en sensores de actitud (ADCS): el aislamiento por canal identifica el sensor responsable de una deriva multicanal, evitando falsos positivos de un detector de maximo unico.
- Gestion termica (THM): el modelo vigila 32 canales a 1 Hz y detecta rafagas intermitentes de 20 s que un umbral estatico no capturaria.
- Validacion en banco de pruebas (FlatSat) y hardware-in-the-loop: los resultados verificados en STM32 permiten integrar el modelo en pipelines de validacion antes del lanzamiento.
- Transferencia a misiones existentes: el modo `c_orb=0` permite aplicar el modelo a datos de OPS-SAT, SMAP o MSL sin reentrenamiento, util para analisis retrospectivo de telemetria historica.
- Investigacion en TinyML aeroespacial: el checkpoint y la cabecera C99 sirven de base para experimentos de cuantizacion y despliegue en MCU de bajo consumo.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Notas |
|---|---:|---|
| Misiones CubeSat no vistas (F1 medio de eventos) | 0,736 | 1,000 en orbitas mixtas y FlatSat Cairo |
| Tasa de falsos positivos en orbita limpia (1 orbita / zero-shot) | 0,17 % / 0,38 % | Sin ajuste con etiquetas de test |
| Adelanto medio en degradacion lenta de 600 s | 139,0 s | 4 de 5 rampas retenidas |
| Deriva multicanal compuesta (1,5 sigma / 2,0 sigma) | 50,0 % / 62,5 % | Frente a 18,8 % / 31,2 % (max-only) y 6,2 % (PCA) |
| Recall en rafagas intermitentes de 20 s | 100,0 % | Contador de persistencia con tope |
| ESA OPS-SAT (OPSSAT-AD, `c_orb=0`, 529 segmentos) | F1 0,416 / ROC-AUC 0,701 | FPR nominal 1,20 % |
| NASA SMAP (55 canales, `c_orb=0`, zero PA) | F1 de eventos 0,519 | VUS-PR 0,416, recall puntual 76,7 % |
| NASA MSL (27 canales, `c_orb=0`, zero PA) | F1 de eventos 0,549 | VUS-PR 0,353, recall puntual 84,2 % |
| HIL en STM32F103C8T6 (600 frames a 72 MHz) | 23,90 ms / 99,83 % paridad | ELF: 22,49 KB Flash / 16,33 KB SRAM |

## Requisitos de hardware

- Inferencia en MCU: ARM Cortex-M3 STM32F103C8T6 (64 KB Flash, 20 KB SRAM, sin FPU); el ELF completo ocupa 22,49 KB de Flash y 16,33 KB de SRAM.
- Inferencia en host: cualquier CPU x86 con PyTorch; el checkpoint INT8 pesa 51.614 B, por lo que no requiere GPU.
- GPU: no necesaria para inferencia; para reentrenamiento o evaluacion a gran escala se puede usar cualquier GPU consumer (RTX 4090) o de datacenter (A100, H100), aunque la model card no especifica requisitos de entrenamiento.
- Despliegue: cabecera C99 (`fdir_weights.h`) para bare-metal; checkpoint `.pt` para PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 23,90 ms por ventana de 600 frames a 72 MHz, equivalente al 2,39 % del presupuesto de CPU a 1 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| OrbitFiLM-TCN v2.1 | TCN + FiLM para FDIR/PHM | no disponible (INT8 51.614 B) | 8 lags, 32 canales a 1 Hz | F1 0,736 en misiones CubeSat no vistas | Apache 2.0 con atribucion |
| Detector max-only (baseline interno) | Umbral estatico | no aplica | no aplica | 18,8 % / 31,2 % en deriva compuesta | no disponible |
| Detector PCA (baseline interno) | PCA | no aplica | 8 lags | 6,2 % en deriva compuesta | no disponible |

No se dispone de informacion sobre otros modelos publicos comparables de FDIR para CubeSats en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para telemetria de CubeSats con 32 canales a 1 Hz; su aplicacion a otras tasas de muestreo o configuraciones de canales requiere adaptacion.
- El rendimiento en dominios externos es moderado: F1 de 0,416 en OPS-SAT y 0,519-0,549 en SMAP/MSL, lo que limita su uso zero-shot en misiones no vistas.
- El pronostico se valido en 4 de 5 rampas de degradacion; no hay garantia de generalizacion a patrones de fallo no representados.
- La licencia Apache 2.0 exige preservar el aviso de atribucion (NOTICE, Copyright 2026 Mohammed-gamil) en cualquier redistribucion o trabajo derivado.
- No se detalla la composicion del dataset de entrenamiento ni posibles sesgos en la telemetria utilizada.
- El checkpoint tiene 0 descargas y 0 likes en Hugging Face, por lo que no cuenta con validacion independiente de la comunidad.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/Medochi/OrbitFiLM-TCN-CubeSat-FDIR
- Repositorio y paper: https://github.com/Mohammed-gamil/CubeSat-AI-Watchdog
