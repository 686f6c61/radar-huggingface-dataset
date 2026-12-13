# LLM-Baremetal/OO

## Resumen

Operating Organism (OO) no es un modelo de lenguaje al uso, sino una imagen de sistema operativo arrancable que integra inferencia LLM en espacio de kernel sobre hardware x86_64 con UEFI. Desarrollado por LLM-Baremetal (Djiby Diop), el proyecto empaqueta un kernel freestanding —sin Linux, Windows, macOS, POSIX ni libc/malloc en tiempo de ejecución— que ejecuta directamente modelos Llama 3.2 1B Instruct o Qwen3-14B mediante un motor de inferencia en C puro, sin CUDA, llama.cpp ni dependencias POSIX.

El repositorio de Hugging Face (22,7 GB) distribuye dos imágenes de USB arrancable: `oo-live-usb.img` (~774 MiB), con Llama 3.2 1B Instruct cuantizado Q4_0 sobre un arena Q8_0 y 4 GB de RAM recomendados, y `oo_live_usb_qwen3-14B.img` (~8,54 GiB), con Qwen3-14B en GGUF v3 Q4_K_M (14,77B parámetros) y 16 GB de RAM recomendados. Ambas incluyen una partición de persistencia GPT de 32 MiB denominada OO-PERSISTENCE.

La relevancia del proyecto es conceptual y de ingeniería: demuestra que un LLM puede ejecutarse en un entorno soberano, sin sistema operativo anfitrión, con drivers reales posteriores a ExitBootServices (AHCI, NVMe, xHCI USB), pila de red propia y TLS 1.2 vía BearSSL. No obstante, se trata de un proyecto incipiente (0 descargas, 1 like en el momento de la consulta), con licencia propietaria y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel UEFI x86_64 bare-metal con motor de inferencia LLM en C freestanding; sustratos neuronales Llama 3.2 1B Instruct y Qwen3-14B |
| Parametros totales | 1B (imagen Llama 3.2) / 14,77B (imagen Qwen3-14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 con arena Q8_0 (Llama 3.2 1B); GGUF v3 Q4_K_M (Qwen3-14B); KV cache INT8 |
| Idiomas soportados | fr, en (segun tags de la model card) |
| Licencia | proprietary-plus-model-notices (kernel propietario, todos los derechos reservados; modelos subyacentes bajo Meta Llama 3.2 Community License y licencia de Qwen3) |
| Formato de pesos | GGUF v3 / binarios embebidos en imagen de disco (.img) |

## Arquitectura y entrenamiento

El componente diferencial es el kernel: un binario `EFI/BOOT/BOOTX64.EFI` que realiza una transición limpia de `ExitBootServices()` a Ring-0 con SMP (temporizador LAPIC, bring-up multi-core INIT-SIPI-SIPI, paginación de 4 niveles, gestor de memoria física y virtual, apagado/reinicio ACPI). La CPU 0 ejecuta el control somático, almacenamiento, interfaz y red, mientras que la CPU 1 y las APs trabajan ejecutando la inferencia neuronal. El motor de inferencia está escrito en C puro, con soporte AVX2+FMA y fallback escalar en CPUs solo SSE2, KV cache INT8 y reutilización de prefijos Cryo-KV.

Los drivers son reales y posteriores a EBS: AHCI SATA, NVMe PCIe y xHCI USB Mass Storage con lectura/escritura sobre la partición OO-PERSISTENCE (checkpoints somáticos verificados con CRC32) y streaming crudo a la partición OO-QWEN3. La red incluye drivers Intel I219-LM/e1000e/e1000, pila Ethernet/ARP/IPv4/ICMP/UDP/DHCP/DNS/TCP y BearSSL TLS 1.2 con entropía RDRAND, validación de reloj CMOS RTC y verificación de anclas X.509. Las sondas de red salientes están desactivadas por defecto; las llamadas se inician por el usuario mediante los comandos `web`, `ping`, `dns` y `https`.

No se dispone de información sobre el entrenamiento de los modelos subyacentes (Llama 3.2 1B Instruct y Qwen3-14B son modelos preexistentes de Meta y Alibaba respectivamente); el trabajo del autor se limita al empaquetado, la integración y el motor de inferencia. La interfaz de escritorio (OO-DESKTOP-NEXT) usa Duktape 2.7.0 (ES5) más TypeScript sobre framebuffer GOP directo (XRGB8888/BGRX8888), con teclado QWERTY por defecto y conmutación a AZERTY.

## Capacidades

- Generación de texto conversacional mediante Llama 3.2 1B Instruct o Qwen3-14B, según la imagen arrancada.
- Inferencia LLM completa en bare metal, sin sistema operativo anfitrión ni capas POSIX.
- Interfaz de escritorio gráfica freestanding con ventanas y chat sobre framebuffer GOP.
- Pila de red TCP/IP propia con cliente HTTPS (TLS 1.2) para consultas iniciadas por el usuario.
- Persistencia en disco mediante partición GPT OO-PERSISTENCE con checkpoints verificados por CRC32.
- Soporte multi-core con reparto de tareas entre CPU 0 (control) y CPUs worker (inferencia).
- Conmutación de teclado QWERTY/AZERTY por comando o clic.
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Demostración de inferencia LLM sin sistema operativo: arrancar la imagen en QEMU/OVMF con `-machine q35` para mostrar un LLM ejecutándose directamente sobre firmware UEFI, útil en docencia e investigación sobre sistemas.
- Investigación en sistemas operativos: servir como base experimental para estudiar transiciones ExitBootServices, bring-up SMP y drivers post-EBS en un contexto con carga de trabajo real (inferencia).
- Entornos de arranque soberanos: escenarios donde se requiere un sistema mínimo, auditable y sin dependencias de un SO comercial para ejecutar un asistente conversacional local.
- Kiosco o terminal de consulta offline: con Llama 3.2 1B y 4 GB de RAM, desplegar un puesto de consulta conversacional en hardware modesto sin instalación de SO.
- Pruebas de hardware y firmware: validar compatibilidad de AHCI, NVMe, xHCI, e1000e e I219-LM en placas x86_64 reales mediante una carga de trabajo LLM reproducible.
- Formación en seguridad de firmware: analizar la superficie de ataque de un kernel propietario no firmado (Secure Boot desactivado) y de una pila TLS embebida en un contexto controlado.
- Prototipado de persistencia somática: experimentar con checkpoints CRC32 y particiones dedicadas para conservar estado entre arranques en la imagen Qwen3-14B de 16 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: >= 4 GB para la imagen Llama 3.2 1B (`-m 4G`); >= 16 GB para la imagen Qwen3-14B (`-m 16G`).
- CPU: x86_64 con UEFI; AVX2+FMA recomendado, con fallback escalar en CPUs solo SSE2 (`-cpu qemu64`).
- GPU: no se utiliza GPU; la inferencia es puramente de CPU (sin CUDA). No aplica VRAM.
- Almacenamiento: unidad USB o imagen de disco; partición OO-PERSISTENCE de 32 MiB en GPT para persistencia real.
- Virtualización: QEMU con OVMF, `-machine q35`, `-enable-kvm`, `-cpu host`, `-smp 4`, dispositivo `qemu-xhci` + `usb-storage` (o AHCI/NVMe) para persistencia post-EBS.
- Arranque físico: requiere desactivar UEFI Secure Boot, ya que `EFI/BOOT/BOOTX64.EFI` no está firmado.
- Opciones de despliegue: imagen de USB arrancable (`dd`, Rufus, balenaEtcher, `hf download`) o QEMU/OVMF. No se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entorno de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Operating Organism (OO) | 1B o 14,77B (segun imagen) | no disponible | Bare-metal UEFI x86_64, motor C propio | Propietaria + avisos de modelos | Hugging Face (0 descargas) |
| Llama 3.2 1B Instruct | 1B | 128K (segun Meta) | Multiples runtimes (llama.cpp, vLLM, etc.) | Meta Llama 3.2 Community License | Amplia |
| Qwen3-14B | 14,77B | 32K nativo, extensible (segun Alibaba) | Multiples runtimes (llama.cpp, vLLM, etc.) | Apache 2.0 (segun Alibaba) | Amplia |

La comparativa directa es limitada: OO no es un modelo nuevo sino un entorno de ejecucion; sus sustratos neuronales son precisamente Llama 3.2 1B y Qwen3-14B, por lo que el rendimiento del modelo coincide con el de estos, condicionado por el motor de inferencia freestanding del autor. No se dispone de datos de benchmarks propios de OO para comparar.

## Limitaciones y advertencias

- Proyecto con 0 descargas y 1 like en el momento de la consulta; madurez y soporte comunitario muy limitados.
- Licencia propietaria: el kernel, drivers, integracion de red/TLS, OPI y OO-DESKTOP-NEXT son propiedad de Djiby Diop con todos los derechos reservados; el uso comercial requiere autorizacion expresa. Los modelos subyacentes mantienen sus propias licencias (Meta Llama 3.2 Community License y la de Qwen3).
- Secure Boot debe desactivarse para arrancar en hardware fisico; el binario EFI no esta firmado.
- Compatibilidad de hardware restringida a los drivers implementados (AHCI, NVMe, xHCI, e1000e, e1000, I219-LM); otros controladores no funcionaran.
- En QEMU, el uso de i440fx con IDE legacy no ofrece persistencia post-EBS y cae en `VOLATILE_SOMA_RAM` (cero escrituras a disco).
- Idiomas declarados limitados a frances e ingles; no se documenta soporte multilingue adicional.
- No se publican benchmarks, latencias ni throughput; el rendimiento real es desconocido.
- Riesgo de alucinacion inherente a los modelos subyacentes (Llama 3.2 1B y Qwen3-14B), no mitigado de forma especifica segun la informacion disponible.
- Sesgos conocidos de los modelos base no documentados en la model card.
- Las sondas de red salientes estan desactivadas por defecto; las llamadas de red requieren accion del usuario.
- Longitud de contexto no especificada; no se debe asumir la del modelo base sin verificacion.
- Ausencia de informacion sobre el entrenamiento o ajuste del motor y sobre validacion en hardware real mas alla de las instrucciones de arranque.

## Enlaces

- Hugging Face: https://huggingface.co/LLM-Baremetal/OO
- Repositorio GitHub (arquitectura y showcase): https://github.com/DjibyDiop/Operating-Organism
- Checksums SHA-256: https://huggingface.co/LLM-Baremetal/OO/resolve/main/SHA256SUMS
- Imagen Llama 3.2 1B: https://huggingface.co/LLM-Baremetal/OO/resolve/main/oo-live-usb.img
- Imagen Qwen3-14B: https://huggingface.co/LLM-Baremetal/OO/resolve/main/oo_live_usb_qwen3-14B.img
